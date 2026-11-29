"""Single execution path: run an operation, time it, and record a REX event.

Every operation, local or provider, goes through Executor. It is the one choke point where
request de-duplication, spending limits and REX recording are enforced, and where permission
checks will be added (Phase 2).

Recording is best-effort by design. Once an operation has run, a telemetry or ledger failure
must never turn its result into an error, because a client retrying a "failed" request could
repeat a side effect (for example, a paid provider call). Failures are reported via
`rex_logged` and the server log.
"""
import logging
from collections.abc import Callable
from dataclasses import dataclass
from time import perf_counter

from .budget import BudgetPolicy
from .contracts import CostBasis, Message, RexEvent, Route, Scope, new_id
from .ledger import Ledger, LimitReached, RequestConflict, RequestInProgress
from .rex import RexLog

log = logging.getLogger("conduit.execution")
# Requests refused before an operation runs (wrong origin, host, token or content type) are
# deliberately not recorded: nothing executed, and any website could otherwise append to the log.


@dataclass(frozen=True)
class ExecutionResult:
    message: Message
    event: RexEvent
    rex_logged: bool
    replayed: bool = False

    def payload(self) -> dict:
        # The REX event is metadata only (no content), so the UI can show it in the execution panel.
        return {"message": self.message.model_dump(), "rex_event_id": self.event.event_id,
                "rex": self.event.model_dump(), "rex_logged": self.rex_logged, "replayed": self.replayed}


@dataclass(frozen=True)
class ProviderOutcome:
    """What a provider adapter returns. cost_usd is None when the provider did not report usage."""

    text: str
    cost_usd: float | None
    provider_calls: int = 1


class ExecutionFailed(Exception):
    def __init__(self, event: RexEvent, rex_logged: bool):
        super().__init__(f"{event.operation} failed")
        self.event = event
        self.rex_logged = rex_logged


class SpendingLimit(Exception):
    """A paid call was not made because of the budget. needs_confirmation: the user may approve and retry."""

    def __init__(self, reason: str, needs_confirmation: bool, event: RexEvent):
        super().__init__(reason)
        self.reason = reason
        self.needs_confirmation = needs_confirmation
        self.event = event


class _NotStarted(Exception):
    """The operation failed before any provider call was made (e.g. the ledger is unavailable)."""


class Executor:
    def __init__(self, rex: RexLog, ledger: Ledger, budget: BudgetPolicy):
        self._rex = rex
        self._ledger = ledger
        self.budget = budget

    def spent(self, scope: Scope) -> tuple[float, float]:
        """(today, this month) spend for the budget display."""
        return self._ledger.spent(scope)

    def run_local(self, scope: Scope, operation: str, produce: Callable[[], str],
                  request_id: str | None = None) -> ExecutionResult:
        """Run a zero-inference operation that returns message text."""
        return self._run(scope, operation, "local", request_id, lambda _execution_id: (produce(), 0, 0.0, "actual"))

    def run_provider(self, scope: Scope, operation: str, call: Callable[[], ProviderOutcome],
                     estimate_usd: float | None, request_id: str | None = None,
                     confirmed: bool = False) -> ExecutionResult:
        """Run a paid provider call, reserving its estimated cost against the budget first.

        estimate_usd should be the worst case (input estimate plus max output tokens at a recorded
        price); None means the cost cannot be estimated, which is treated as over the limit.
        """
        def attempt(execution_id: str):
            try:
                self._ledger.reserve(scope, execution_id, estimate_usd, self.budget, confirmed)
            except LimitReached as exc:
                event = self._event(scope, execution_id, request_id, operation, "provider", "blocked",
                                    perf_counter(), 0, 0.0, "actual", exc.reason)
                raise SpendingLimit(exc.reason, self.budget.on_limit == "ask", event) from exc
            except Exception as exc:  # Fail closed: no budget check, no paid call.
                raise _NotStarted() from exc
            outcome = call()
            if outcome.cost_usd is not None:
                cost, basis = outcome.cost_usd, "actual"
            else:
                cost, basis = (estimate_usd, "estimated") if estimate_usd is not None else (None, "unavailable")
            if outcome.cost_usd is not None:
                self._after(lambda: self._ledger.settle(execution_id, outcome.cost_usd), "settle spend")
            # Otherwise the reservation stays as the recorded spend.
            return outcome.text, outcome.provider_calls, cost, basis

        return self._run(scope, operation, "provider", request_id, attempt)

    def _run(self, scope: Scope, operation: str, route: Route, request_id: str | None,
             attempt: Callable[[str], tuple[str, int, float | None, CostBasis]]) -> ExecutionResult:
        execution_id = new_id()
        start = perf_counter()
        if request_id is not None:
            try:
                stored = self._ledger.claim(scope, request_id, operation)
            except (RequestInProgress, RequestConflict):
                raise
            except Exception as exc:  # Fail closed: without the ledger, a duplicate cannot be ruled out.
                event = self._event(scope, execution_id, request_id, operation, route, "failure", start, 0, 0.0,
                                    "actual", type(exc).__name__)
                raise ExecutionFailed(event, self._record(event)) from exc
            if stored is not None:
                return _replay(stored)
        try:
            text, provider_calls, cost, basis = attempt(execution_id)
        except SpendingLimit as exc:
            self._release(scope, request_id)
            self._record(exc.event)
            raise
        except _NotStarted as exc:
            self._release(scope, request_id)
            event = self._event(scope, execution_id, request_id, operation, route, "failure", start, 0, 0.0, "actual",
                                type(exc.__cause__).__name__)
            raise ExecutionFailed(event, self._record(event)) from exc
        except Exception as exc:
            self._release(scope, request_id)
            # A failed provider call may still have been charged; its reservation stays at the estimate.
            event = self._event(scope, execution_id, request_id, operation, route, "failure", start,
                                1 if route == "provider" else 0, None if route == "provider" else 0.0,
                                "unavailable" if route == "provider" else "actual", type(exc).__name__)
            raise ExecutionFailed(event, self._record(event)) from exc
        message = Message(principal_id=scope.principal_id, workspace_id=scope.workspace_id,
                          origin="provider" if route == "provider" else "local", execution_id=execution_id, text=text)
        event = self._event(scope, execution_id, request_id, operation, route, "success", start, provider_calls, cost, basis)
        result = ExecutionResult(message, event, self._record(event))
        if request_id is not None:
            self._after(lambda: self._ledger.finish(scope, request_id, result.payload()), "store request result")
        return result

    def _release(self, scope: Scope, request_id: str | None) -> None:
        if request_id is not None:
            self._after(lambda: self._ledger.finish(scope, request_id, None), "release request")

    @staticmethod
    def _event(scope: Scope, execution_id: str, request_id: str | None, operation: str, route: Route, status: str,
               start: float, provider_calls: int, cost: float | None, basis: CostBasis,
               error: str | None = None) -> RexEvent:
        return RexEvent(execution_id=execution_id, request_id=request_id, principal_id=scope.principal_id,
                        workspace_id=scope.workspace_id, route=route, operation=operation, status=status,
                        duration_ms=round((perf_counter() - start) * 1000, 3), provider_calls=provider_calls,
                        inference_cost_usd=cost, cost_basis=basis, error=error)

    def _record(self, event: RexEvent) -> bool:
        try:
            self._rex.append(event.model_dump())
            return True
        except Exception:  # Broad on purpose: telemetry must not fail a completed operation.
            log.warning("REX event %s (%s) could not be written", event.event_id, event.operation, exc_info=True)
            return False

    @staticmethod
    def _after(step: Callable[[], None], what: str) -> None:
        """Run a bookkeeping step after an operation; log failures instead of raising them."""
        try:
            step()
        except Exception:
            log.warning("Ledger step failed: %s", what, exc_info=True)


def _replay(stored: dict) -> ExecutionResult:
    """Rebuild a stored result for a repeated request ID, without re-running the operation."""
    message = Message.model_validate(stored["message"])
    if "rex" in stored:
        event = RexEvent.model_validate(stored["rex"])
    else:  # stored before 0.0.3 added the event to the payload
        event = RexEvent.model_construct(event_id=stored["rex_event_id"], execution_id=message.execution_id)
    return ExecutionResult(message, event, stored["rex_logged"], replayed=True)
