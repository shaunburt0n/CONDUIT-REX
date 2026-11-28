import tempfile
import unittest
from pathlib import Path
from time import sleep
from fastapi.testclient import TestClient
from backend.app import create_app
from backend.contracts import MESSAGE_SCHEMA, REX_SCHEMA, Message, RexEvent
from backend.execution import ExecutionFailed, Executor
from backend.rex import RexLog


class ShellTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.client = TestClient(create_app(self.root), base_url="http://localhost:8765")
        self.addCleanup(self.client.close)

    def test_shell_and_status(self):
        self.assertIn("CONDUIT", self.client.get("/").text)
        self.assertEqual(self.client.get("/app.js").status_code, 200)
        self.assertFalse(self.client.get("/api/status").json()["provider_configured"])
        self.assertFalse((self.root / "rex").exists())

    def events(self):
        lines = (self.root / "rex" / "events.jsonl").read_text().splitlines()
        return [RexEvent.model_validate_json(line) for line in lines]

    def test_local_execution_is_logged(self):
        response = self.client.post("/api/shell/check", json={})
        self.assertEqual(response.status_code, 200)
        result = response.json()
        [event] = self.events()
        self.assertTrue(result["rex_logged"])
        self.assertEqual(result["message"]["origin"], "local")
        self.assertEqual(result["rex_event_id"], event.event_id)
        self.assertEqual(event.execution_id, result["message"]["execution_id"])
        self.assertEqual((event.schema_version, event.status), (2, "success"))
        self.assertEqual(event.provider_calls, 0)
        self.assertEqual((event.inference_cost_usd, event.cost_basis), (0, "actual"))

    def test_cross_origin_rejected(self):
        self.assertEqual(self.client.post("/api/shell/check", json={}, headers={"Origin": "https://example.com"}).status_code, 403)
        self.assertEqual(self.client.get("/api/status", headers={"Host": "example.com"}).status_code, 400)
        self.assertFalse((self.root / "rex").exists())  # nothing ran, and websites must not be able to fill the log

    def test_wrong_content_type_rejected(self):
        self.assertEqual(self.client.post("/api/shell/check", content="{}", headers={"Content-Type": "text/plain"}).status_code, 415)
        self.assertFalse((self.root / "rex").exists())

    def test_log_failure_still_returns_result(self):
        # A completed operation must not be reported as failed, or a client retry could repeat it.
        (self.root / "rex").write_text("not a directory")
        with self.assertLogs("conduit.execution", "WARNING"):
            response = self.client.post("/api/shell/check", json={})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["rex_logged"])
        self.assertEqual(response.json()["message"]["origin"], "local")


class ContractTests(unittest.TestCase):
    def test_schema_constants_match_models(self):
        self.assertEqual(Message.model_fields["schema_version"].default, MESSAGE_SCHEMA)
        self.assertEqual(RexEvent.model_fields["schema_version"].default, REX_SCHEMA)
        # Defaults are not validated on creation, so round-trip to check they pass their own Literal.
        message = Message(origin="local", execution_id="x", text="t")
        Message.model_validate(message.model_dump())
        event = RexEvent(execution_id="x", route="local", operation="o", status="success", duration_ms=0,
                         provider_calls=0, inference_cost_usd=0, cost_basis="actual")
        RexEvent.model_validate(event.model_dump())


class ExecutorTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.executor = Executor(RexLog(self.root))

    def test_duration_covers_operation(self):
        result = self.executor.run_local("test.slow", lambda: sleep(0.02) or "done")
        self.assertGreaterEqual(result.event.duration_ms, 20)

    def test_operation_failure_is_recorded(self):
        def broken():
            raise RuntimeError("private detail")
        with self.assertRaises(ExecutionFailed) as caught:
            self.executor.run_local("test.broken", broken)
        self.assertTrue(caught.exception.rex_logged)
        line = (self.root / "rex" / "events.jsonl").read_text()
        event = RexEvent.model_validate_json(line)
        self.assertEqual((event.status, event.error), ("failure", "RuntimeError"))
        self.assertNotIn("private detail", line)


if __name__ == "__main__":
    unittest.main()
