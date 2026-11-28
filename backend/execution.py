"""Single execution path: run an operation, time it, and record a REX event.

Recording is best-effort by design. Once an operation has run, a telemetry
failure must never turn its result into an error, because a client retrying
a "failed" request could repeat a side effect (for example, a paid provider
call). Logging failures are reported via `rex_logged` and the server log.
Only local operations exist so far; provider routes will be added here.
"""
import logging
from collections.abc import Callable
from dataclasses import dataclass
from time import perf_counter

from .contracts import Message, RexEvent, new_id
from .rex import RexLog

log = logging.getLogger("conduit.execution")
# Requests refused before an operation runs (wrong origin, host or content type) are deliberately
# not recorded: nothing executed, and any website could otherwise append to the log.


@dataclass(frozen=True)
class ExecutionResult:
    message: Message
    event: RexEvent
    rex_logged: bool


class ExecutionFailed(Exception):
    def __init__(self, event: RexEvent, rex_logged: bool):
        super().__init__(f"{event.operation} failed")
        self.event = event
        self.rex_logged = rex_logged


class Executor:
    def __init__(self, rex: RexLog):
        self._rex = rex

    def run_local(self, operation: str, produce: Callable[[], str]) -> ExecutionResult:
        """Run a zero-inference operation that returns message text."""
        execution_id = new_id()
        start = perf_counter()
        try:
            text = produce()
        except Exception as exc:
            event = self._local_event(execution_id, operation, "failure", start, type(exc).__name__)
            raise ExecutionFailed(event, self._record(event)) from exc
        message = Message(origin="local", execution_id=execution_id, text=text)
        event = self._local_event(execution_id, operation, "success", start)
        return ExecutionResult(message, event, self._record(event))

    @staticmethod
    def _local_event(execution_id: str, operation: str, status: str, start: float,
                     error: str | None = None) -> RexEvent:
        return RexEvent(execution_id=execution_id, route="local", operation=operation, status=status,
                        duration_ms=round((perf_counter() - start) * 1000, 3), provider_calls=0,
                        inference_cost_usd=0.0, cost_basis="actual", error=error)

    def _record(self, event: RexEvent) -> bool:
        try:
            self._rex.append(event.model_dump())
            return True
        except Exception:  # Broad on purpose: telemetry must not fail a completed operation.
            log.warning("REX event %s (%s) could not be written", event.event_id, event.operation, exc_info=True)
            return False
