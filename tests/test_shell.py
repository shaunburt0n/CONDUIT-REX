import json
import logging
import re
import tempfile
import unittest
from pathlib import Path
import time
from time import sleep
from unittest import mock

from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.app import FRONTEND, create_app
from backend.budget import BudgetPolicy
from backend.contracts import MESSAGE_SCHEMA, REX_SCHEMA, Message, RexEvent, Scope
from backend.credentials import MASK, MemoryStore, install_log_redaction
from backend.execution import ExecutionFailed, Executor, ProviderOutcome, SpendingLimit
from backend.ledger import Ledger, RequestConflict, RequestInProgress
from backend.rex import RexLog
from backend.security import TOKEN_HEADER

TOKEN = "launch-token-for-tests-0123456789abcdef"
BASE = "http://localhost:8765"
# The only fields a REX event may have. Adding one means updating this list after confirming it
# holds metadata only (threat model S6).
REX_FIELDS = {"schema_version", "event_id", "execution_id", "request_id", "principal_id", "workspace_id",
              "timestamp", "route", "operation", "status", "duration_ms", "provider_calls",
              "inference_cost_usd", "cost_basis", "error"}


class TempDirTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def events(self):
        lines = (self.root / "rex" / "events.jsonl").read_text(encoding="utf-8").splitlines()
        return [RexEvent.model_validate_json(line) for line in lines]


class AppTest(TempDirTest):
    def setUp(self):
        super().setUp()
        self.app = create_app(self.root, TOKEN)
        self.client = self.make_client(TOKEN)

    def make_client(self, token=None):
        client = TestClient(self.app, base_url=BASE, headers={TOKEN_HEADER: token} if token else None)
        self.addCleanup(client.close)
        return client


class ShellTests(AppTest):
    def test_shell_and_status(self):
        self.assertIn("CONDUIT", self.client.get("/").text)
        self.assertEqual(self.client.get("/app.js").status_code, 200)
        status = self.client.get("/api/status").json()
        self.assertFalse(status["provider_configured"])
        self.assertEqual((status["version"], status["rex_schema"]), ("0.0.3", REX_SCHEMA))
        self.assertFalse((self.root / "rex").exists())

    def test_local_execution_is_logged(self):
        response = self.client.post("/api/shell/check", json={})
        self.assertEqual(response.status_code, 200)
        result = response.json()
        [event] = self.events()
        self.assertTrue(result["rex_logged"])
        self.assertEqual(result["message"]["origin"], "local")
        self.assertEqual(result["rex_event_id"], event.event_id)
        self.assertEqual(event.execution_id, result["message"]["execution_id"])
        self.assertEqual((event.schema_version, event.status), (REX_SCHEMA, "success"))
        self.assertEqual((event.principal_id, event.workspace_id), ("local", "default"))
        self.assertEqual((result["message"]["principal_id"], result["message"]["workspace_id"]), ("local", "default"))
        self.assertEqual(event.provider_calls, 0)
        self.assertEqual((event.inference_cost_usd, event.cost_basis), (0, "actual"))
        self.assertEqual(RexEvent.model_validate(result["rex"]), event)  # the panel shows the logged event

    def test_repeated_request_id_runs_once(self):
        first = self.client.post("/api/shell/check", json={"request_id": "request-0001"}).json()
        second = self.client.post("/api/shell/check", json={"request_id": "request-0001"}).json()
        self.assertEqual(first["message"]["id"], second["message"]["id"])
        self.assertTrue(second["replayed"])
        self.assertEqual(first["rex"], second["rex"])
        self.assertEqual(len(self.events()), 1)

    def test_budget_shows_limits_and_spend(self):
        budget = self.client.get("/api/budget").json()
        self.assertEqual(budget["limits"], BudgetPolicy().model_dump())
        self.assertEqual(budget["spent"], {"today_usd": 0, "month_usd": 0})
        self.assertEqual(self.make_client().get("/api/budget").status_code, 401)

    def test_budget_unavailable_when_ledger_unreadable(self):
        with mock.patch("backend.ledger.Ledger.spent", side_effect=OSError("disk")):
            self.assertEqual(self.client.get("/api/budget").status_code, 503)

    def test_cross_origin_rejected(self):
        self.assertEqual(self.client.post("/api/shell/check", json={}, headers={"Origin": "https://example.com"}).status_code, 403)
        self.assertEqual(self.client.get("/api/status", headers={"Host": "example.com"}).status_code, 400)
        self.assertFalse((self.root / "rex").exists())  # nothing ran, and websites must not be able to fill the log

    def test_wrong_content_type_rejected(self):
        self.assertEqual(self.client.post("/api/shell/check", content="{}", headers={"Content-Type": "text/plain"}).status_code, 415)
        self.assertFalse((self.root / "rex").exists())
        # Media types are case-insensitive.
        self.assertEqual(self.client.post("/api/shell/check", content="{}", headers={"Content-Type": "Application/JSON"}).status_code, 200)

    def test_log_failure_still_returns_result(self):
        # A completed operation must not be reported as failed, or a client retry could repeat it.
        (self.root / "rex").write_text("not a directory", encoding="utf-8")
        with self.assertLogs("conduit.execution", "WARNING"):
            response = self.client.post("/api/shell/check", json={})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["rex_logged"])
        self.assertEqual(response.json()["message"]["origin"], "local")


class SessionTests(AppTest):
    """S3: every /api/* request needs the per-launch token header."""

    def test_api_requires_token(self):
        anonymous = self.make_client()
        self.assertEqual(anonymous.get("/api/status").status_code, 401)
        self.assertEqual(anonymous.post("/api/shell/check", json={}).status_code, 401)
        self.assertEqual(anonymous.get("/").status_code, 200)  # the page itself holds no secrets
        self.assertFalse((self.root / "rex").exists())

    def test_wrong_token_rejected(self):
        self.assertEqual(self.make_client("wrong-token").get("/api/status").status_code, 401)

    def test_cookie_is_not_accepted(self):
        # Cookies are shared between all ports on 127.0.0.1, so they must not grant access.
        anonymous = self.make_client()
        anonymous.cookies.set("conduit_session", TOKEN)
        self.assertEqual(anonymous.get("/api/status").status_code, 401)


class GateTests(AppTest):
    """S2: a new route is protected without any per-route code."""

    def test_new_route_protected_by_default(self):
        self.app.router.routes.insert(0, APIRoute("/api/dummy", lambda: {"ran": True}, methods=["POST"]))
        self.assertEqual(self.client.post("/api/dummy", json={}).json(), {"ran": True})
        self.assertEqual(self.make_client().post("/api/dummy", json={}).status_code, 401)  # no token
        self.assertEqual(self.client.post("/api/dummy", json={}, headers={"Origin": "https://example.com"}).status_code, 403)
        self.assertEqual(self.client.post("/api/dummy", content="x", headers={"Content-Type": "text/plain"}).status_code, 415)


class HeaderTests(AppTest):
    """S5: strict browser security policy on every response."""

    def test_security_headers(self):
        for path in ("/", "/app.js", "/api/status"):
            headers = self.client.get(path).headers
            csp = headers["content-security-policy"]
            self.assertIn("script-src 'self'", csp)
            self.assertNotIn("unsafe-inline", csp)
            self.assertEqual(headers["x-content-type-options"], "nosniff")
            self.assertEqual(headers["x-frame-options"], "DENY")
        self.assertEqual(self.client.get("/api/status").headers["cache-control"], "no-store")
        self.assertIn("frame-ancestors 'none'", self.make_client().get("/api/status").headers["content-security-policy"])

    def test_page_has_no_inline_script_or_style(self):
        # Inline code would be blocked by the policy; keeping the page free of it keeps the policy strict.
        html = (FRONTEND / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"<script(?![^>]*\bsrc=)[^>]*>|<style|\sstyle=|\son[a-z]+=", html, re.I))


class RexTests(TempDirTest):
    """S6: REX holds metadata only and is bounded in size."""

    def test_event_fields_are_metadata_only(self):
        self.assertEqual(set(RexEvent.model_fields), REX_FIELDS)
        for field in RexEvent.model_fields:
            self.assertNotRegex(field, r"prompt|content|text|body|input|output|message|key|token|secret")

    def test_rotation_failure_does_not_drop_events(self):
        log = RexLog(self.root, max_bytes=10)
        log.append({"n": 1})
        with mock.patch("backend.rex.os.replace", side_effect=PermissionError("file in use")):
            log.append({"n": 2})
        self.assertIn('"n":2', (self.root / "rex" / "events.jsonl").read_text(encoding="utf-8"))

    def test_log_rotates_at_size_limit(self):
        log = RexLog(self.root, max_bytes=200, backups=2)
        for n in range(40):
            log.append({"n": n, "padding": "x" * 20})
        names = sorted(p.name for p in (self.root / "rex").iterdir())
        self.assertEqual(names, ["events.1.jsonl", "events.2.jsonl", "events.jsonl"])
        self.assertIn('"n":39', (self.root / "rex" / "events.jsonl").read_text(encoding="utf-8"))


class ContractTests(unittest.TestCase):
    def test_schema_constants_match_models(self):
        self.assertEqual(Message.model_fields["schema_version"].default, MESSAGE_SCHEMA)
        self.assertEqual(RexEvent.model_fields["schema_version"].default, REX_SCHEMA)
        # Defaults are not validated on creation, so round-trip to check they pass their own Literal.
        message = Message(principal_id="p", workspace_id="w", origin="local", execution_id="x", text="t")
        Message.model_validate(message.model_dump())
        event = RexEvent(execution_id="x", principal_id="p", workspace_id="w", route="local", operation="o",
                         status="success", duration_ms=0, provider_calls=0, inference_cost_usd=0, cost_basis="actual")
        RexEvent.model_validate(event.model_dump())

    def test_scope_required_on_records(self):
        # S7: every message and event says whose it is.
        with self.assertRaises(ValidationError):
            Message(origin="local", execution_id="x", text="t")


class CredentialTests(AppTest):
    """S1: keys are stored outside files and never appear in logs, responses or REX."""

    FAKE_KEY = "sk-test-FAKEKEY0123456789abcdefghij"

    def test_key_never_leaks(self):
        install_log_redaction()
        store = MemoryStore()
        store.set("openai", self.FAKE_KEY)
        self.assertEqual(store.get("openai"), self.FAKE_KEY)
        log = logging.getLogger("conduit.test")
        with self.assertLogs("conduit.test", "WARNING") as captured:
            log.warning("calling provider with %s", self.FAKE_KEY)
            try:
                raise RuntimeError(f"auth failed for {self.FAKE_KEY}")
            except RuntimeError:
                log.exception("provider error")
        for record in captured.records:
            text = record.getMessage() + (record.exc_text or "")
            self.assertNotIn(self.FAKE_KEY, text)
            self.assertIn(MASK, text)
        responses = [self.client.get("/api/status").text, self.client.post("/api/shell/check", json={}).text]
        for text in responses + [(self.root / "rex" / "events.jsonl").read_text(encoding="utf-8")]:
            self.assertNotIn(self.FAKE_KEY, text)

    def test_unregistered_key_shapes_and_launch_token_redacted(self):
        with self.assertLogs("conduit.test", "WARNING") as captured:
            logging.getLogger("conduit.test").warning("key sk-ant-api03-ABCDEFGHIJKLMNOPQRSTUV and token %s", TOKEN)
        message = captured.records[0].getMessage()
        self.assertNotIn("ABCDEFGHIJKLMNOPQRSTUV", message)
        self.assertNotIn(TOKEN, message)

    def test_exception_arguments_redacted(self):
        install_log_redaction()
        MemoryStore().set("openai", self.FAKE_KEY)
        with self.assertLogs("conduit.test", "WARNING") as captured:
            logging.getLogger("conduit.test").warning("provider error: %s", RuntimeError(f"bad key {self.FAKE_KEY}"))
        self.assertNotIn(self.FAKE_KEY, captured.records[0].getMessage())

    def test_numeric_arguments_keep_type(self):
        with self.assertLogs("conduit.test", "WARNING") as captured:
            logging.getLogger("conduit.test").warning("status %d", 200)
        self.assertEqual(captured.records[0].getMessage(), "status 200")

    def test_credential_names_validated(self):
        with self.assertRaises(ValueError):
            MemoryStore().set("../evil", "value-12345678")


class FakeProvider:
    def __init__(self, cost_usd=0.01, fail=False):
        self.calls = 0
        self.cost_usd = cost_usd
        self.fail = fail

    def __call__(self):
        self.calls += 1
        if self.fail:
            raise RuntimeError("provider down: private detail")
        return ProviderOutcome(text="reply", cost_usd=self.cost_usd)


class ExecutorTests(TempDirTest):
    scope = Scope()

    def make(self, **budget):
        self.ledger = Ledger(self.root / "ledger" / "ledger.sqlite3")
        return Executor(RexLog(self.root), self.ledger, BudgetPolicy(**budget))

    def test_duration_covers_operation(self):
        result = self.make().run_local(self.scope, "test.slow", lambda: sleep(0.02) or "done")
        self.assertGreaterEqual(result.event.duration_ms, 20)

    def test_operation_failure_is_recorded(self):
        def broken():
            raise RuntimeError("private detail")
        with self.assertRaises(ExecutionFailed) as caught:
            self.make().run_local(self.scope, "test.broken", broken)
        self.assertTrue(caught.exception.rex_logged)
        line = (self.root / "rex" / "events.jsonl").read_text(encoding="utf-8")
        event = RexEvent.model_validate_json(line)
        self.assertEqual((event.status, event.error), ("failure", "RuntimeError"))
        self.assertNotIn("private detail", line)

    def test_request_in_progress_refused(self):
        executor = self.make()
        self.ledger.claim(self.scope, "req-in-progress", "test.op")
        with self.assertRaises(RequestInProgress):
            executor.run_local(self.scope, "test.op", lambda: "x", request_id="req-in-progress")

    def test_abandoned_request_can_be_retried(self):
        executor = self.make()
        self.ledger.claim(self.scope, "req-abandoned", "test.op")
        with mock.patch("backend.ledger.time.time", return_value=time.time() + 11 * 60):
            self.assertEqual(executor.run_local(self.scope, "test.op", lambda: "ok", request_id="req-abandoned").message.text, "ok")

    def test_running_claims_released_on_restart(self):
        self.make()
        self.ledger.claim(self.scope, "req-crashed", "test.op")
        restarted = Ledger(self.ledger.path)
        self.assertIsNone(restarted.claim(self.scope, "req-crashed", "test.op"))

    def test_request_id_reused_for_other_operation_refused(self):
        executor = self.make()
        executor.run_local(self.scope, "test.one", lambda: "x", request_id="req-reused-1")
        with self.assertRaises(RequestConflict):
            executor.run_local(self.scope, "test.two", lambda: "y", request_id="req-reused-1")

    def test_ledger_failure_on_claim_is_handled(self):
        executor = self.make()
        (self.root / "ledger").write_text("not a directory", encoding="utf-8")
        with self.assertRaises(ExecutionFailed) as caught:
            executor.run_local(self.scope, "test.op", lambda: "x", request_id="req-no-ledger")
        self.assertTrue(caught.exception.rex_logged)

    def test_failed_request_can_be_retried(self):
        executor = self.make()
        with self.assertRaises(ExecutionFailed):
            executor.run_local(self.scope, "test.op", lambda: 1 / 0, request_id="req-retry-01")
        self.assertFalse(executor.run_local(self.scope, "test.op", lambda: "ok", request_id="req-retry-01").replayed)

    def test_bookkeeping_failure_after_run_still_returns_result(self):
        executor = self.make()
        with mock.patch.object(self.ledger, "finish", side_effect=OSError("disk full")), \
                self.assertLogs("conduit.execution", "WARNING"):
            result = executor.run_local(self.scope, "test.op", lambda: "ok", request_id="req-bookkeep")
        self.assertEqual(result.message.text, "ok")

    def test_provider_call_within_budget(self):
        executor, provider = self.make(), FakeProvider(cost_usd=0.02)
        result = executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10)
        self.assertEqual(provider.calls, 1)
        self.assertEqual((result.event.inference_cost_usd, result.event.cost_basis), (0.02, "actual"))
        self.assertEqual(result.message.origin, "provider")
        self.assertAlmostEqual(self.ledger.spent(self.scope)[0], 0.02)  # reservation settled to the actual cost

    def test_over_limit_blocks_before_any_call(self):
        executor, provider = self.make(per_request_usd=0.05, on_limit="block"), FakeProvider()
        with self.assertRaises(SpendingLimit) as caught:
            executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10, confirmed=True)
        self.assertEqual(provider.calls, 0)
        self.assertEqual((caught.exception.reason, caught.exception.needs_confirmation), ("per_request_limit", False))
        [event] = self.events()
        self.assertEqual((event.status, event.provider_calls, event.error), ("blocked", 0, "per_request_limit"))

    def test_ask_policy_runs_after_confirmation(self):
        executor, provider = self.make(per_request_usd=0.05, on_limit="ask"), FakeProvider()
        with self.assertRaises(SpendingLimit) as caught:
            executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10)
        self.assertTrue(caught.exception.needs_confirmation)
        executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10, confirmed=True)
        self.assertEqual(provider.calls, 1)

    def test_unknown_cost_is_not_assumed_to_fit(self):
        executor, provider = self.make(on_limit="block"), FakeProvider()
        with self.assertRaises(SpendingLimit) as caught:
            executor.run_provider(self.scope, "test.chat", provider, estimate_usd=None)
        self.assertEqual((caught.exception.reason, provider.calls), ("unknown_cost", 0))

    def test_daily_limit_accumulates(self):
        executor, provider = self.make(per_request_usd=None, daily_usd=1.0, on_limit="block"), FakeProvider(cost_usd=0.6)
        executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.6)
        with self.assertRaises(SpendingLimit) as caught:
            executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.6)
        self.assertEqual((caught.exception.reason, provider.calls), ("daily_limit", 1))

    def test_confirmed_unknown_cost_still_counts(self):
        executor, provider = self.make(per_request_usd=0.25, daily_usd=1.0, on_limit="ask"), FakeProvider(cost_usd=None)
        executor.run_provider(self.scope, "test.chat", provider, estimate_usd=None, confirmed=True)
        self.assertAlmostEqual(self.ledger.spent(self.scope)[0], 0.25)  # not free: reserved at the per-request limit

    def test_unreported_cost_recorded_as_estimate(self):
        result = self.make().run_provider(self.scope, "test.chat", FakeProvider(cost_usd=None), estimate_usd=0.08)
        self.assertEqual((result.event.inference_cost_usd, result.event.cost_basis), (0.08, "estimated"))

    def test_failed_call_keeps_reservation(self):
        executor = self.make()
        with self.assertRaises(ExecutionFailed) as caught:
            executor.run_provider(self.scope, "test.chat", FakeProvider(fail=True), estimate_usd=0.10)
        self.assertEqual((caught.exception.event.provider_calls, caught.exception.event.cost_basis), (1, "unavailable"))
        self.assertAlmostEqual(self.ledger.spent(self.scope)[0], 0.10)  # it may have been charged
        self.assertNotIn("private detail", (self.root / "rex" / "events.jsonl").read_text(encoding="utf-8"))

    def test_provider_retry_with_same_request_id_calls_once(self):
        executor, provider = self.make(), FakeProvider()
        first = executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10, request_id="req-paid-001")
        second = executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10, request_id="req-paid-001")
        self.assertEqual((provider.calls, second.replayed, second.message.id), (1, True, first.message.id))

    def test_ledger_unavailable_fails_closed(self):
        executor, provider = self.make(), FakeProvider()
        (self.root / "ledger").write_text("not a directory", encoding="utf-8")
        with self.assertRaises(ExecutionFailed) as caught:
            executor.run_provider(self.scope, "test.chat", provider, estimate_usd=0.10)
        self.assertEqual((provider.calls, caught.exception.event.provider_calls), (0, 0))

    def test_budget_file(self):
        config = self.root / "config"
        config.mkdir()
        (config / "budget.json").write_text(json.dumps({"daily_usd": 5, "on_limit": "block"}), encoding="utf-8")
        policy = BudgetPolicy.load(config / "budget.json")
        self.assertEqual((policy.daily_usd, policy.on_limit, policy.per_request_usd), (5, "block", 0.25))
        (config / "budget.json").write_text(json.dumps({"daily_usd": 2}), encoding="utf-8-sig")  # Windows BOM
        self.assertEqual(BudgetPolicy.load(config / "budget.json").daily_usd, 2)
        (config / "budget.json").write_text(json.dumps({"daily_usd": -1}), encoding="utf-8")
        with self.assertRaises(ValidationError):
            create_app(self.root, TOKEN)  # an invalid budget stops startup instead of being ignored


if __name__ == "__main__":
    unittest.main()
