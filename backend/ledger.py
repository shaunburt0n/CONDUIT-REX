"""Local ledger for spend reservations and request de-duplication (threat model S4).

Uses Python's built-in sqlite3 so that budget checks and request claims are atomic and survive
restarts. It is kept in its own database file, separate from conversation storage (SQLite,
approved for Phase 1 in C-028), so the money and duplicate guards keep their own failure rules.

Failure policy: anything that guards money or duplicate execution fails closed *before* an
operation runs. After an operation has run, ledger write failures are logged, never raised,
so a completed (possibly paid) operation is not reported as failed and retried.
"""
import json
import sqlite3
import time
from contextlib import closing
from pathlib import Path
from threading import Lock

from .budget import BudgetPolicy, limit_reason
from .contracts import Scope

SCHEMA = 1
REQUEST_TTL_SECONDS = 24 * 3600
# A request still marked running after this long is treated as abandoned (e.g. a crash or a
# failed bookkeeping write) and may be retried.
RUNNING_TIMEOUT_SECONDS = 10 * 60


class RequestInProgress(Exception):
    """The same request ID is already running."""


class RequestConflict(Exception):
    """The request ID was already used for a different operation."""


class LimitReached(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


class Ledger:
    def __init__(self, path: Path):
        self.path = path
        self._lock = Lock()
        self._ready = False

    def _connect(self) -> sqlite3.Connection:
        if not self._ready:
            self.path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.path, timeout=5, isolation_level=None)
        if not self._ready:
            conn.executescript(f"""
                CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                INSERT OR IGNORE INTO meta VALUES ('schema', '{SCHEMA}');
                CREATE TABLE IF NOT EXISTS requests (
                    principal_id TEXT NOT NULL, workspace_id TEXT NOT NULL, request_id TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    state TEXT NOT NULL CHECK (state IN ('running', 'done', 'failed')),
                    result TEXT, created REAL NOT NULL,
                    PRIMARY KEY (principal_id, workspace_id, request_id));
                CREATE TABLE IF NOT EXISTS spend (
                    execution_id TEXT PRIMARY KEY, principal_id TEXT NOT NULL, workspace_id TEXT NOT NULL,
                    created REAL NOT NULL, usd REAL NOT NULL,
                    state TEXT NOT NULL CHECK (state IN ('reserved', 'settled')));
                CREATE INDEX IF NOT EXISTS spend_scope_time ON spend (principal_id, workspace_id, created);
            """)
            # Nothing can be running when the server starts; release claims left by a crash.
            conn.execute("UPDATE requests SET state='failed' WHERE state='running'")
            self._ready = True
        return conn

    # --- Request de-duplication -------------------------------------------------------------

    def claim(self, scope: Scope, request_id: str, operation: str) -> dict | None:
        """Claim a request ID. Returns the stored result if it already completed, else None.

        Raises RequestInProgress if it is running, RequestConflict if the ID belongs to another
        operation. A previously failed or abandoned request may be retried.
        """
        key = (scope.principal_id, scope.workspace_id, request_id)
        now = time.time()
        with self._lock, closing(self._connect()) as conn:
            conn.execute("BEGIN IMMEDIATE")
            try:
                conn.execute("DELETE FROM requests WHERE created < ? AND state != 'running'", (now - REQUEST_TTL_SECONDS,))
                row = conn.execute("SELECT operation, state, result, created FROM requests "
                                   "WHERE principal_id=? AND workspace_id=? AND request_id=?", key).fetchone()
                if row and row[0] != operation:
                    raise RequestConflict(request_id)
                if row and row[1] == "done":
                    conn.execute("COMMIT")
                    return json.loads(row[2])
                if row and row[1] == "running" and now - row[3] < RUNNING_TIMEOUT_SECONDS:
                    raise RequestInProgress(request_id)
                conn.execute("INSERT OR REPLACE INTO requests VALUES (?, ?, ?, ?, 'running', NULL, ?)", (*key, operation, now))
                conn.execute("COMMIT")
                return None
            except BaseException:
                if conn.in_transaction:
                    conn.execute("ROLLBACK")
                raise

    def finish(self, scope: Scope, request_id: str, result: dict | None) -> None:
        """Mark a claimed request done (with its result) or failed (result None)."""
        state, payload = ("done", json.dumps(result)) if result is not None else ("failed", None)
        with self._lock, closing(self._connect()) as conn:
            conn.execute("UPDATE requests SET state=?, result=? WHERE principal_id=? AND workspace_id=? AND request_id=?",
                         (state, payload, scope.principal_id, scope.workspace_id, request_id))

    # --- Spend --------------------------------------------------------------------------------

    def reserve(self, scope: Scope, execution_id: str, estimate_usd: float | None, policy: BudgetPolicy,
                confirmed: bool) -> None:
        """Atomically check limits and reserve the estimated cost before a paid call.

        Raises LimitReached unless the call fits, or the policy is "ask" and the user confirmed.
        A confirmed call of unknown cost reserves the per-request limit, so it still counts
        against daily and monthly limits instead of counting as free.
        """
        with self._lock, closing(self._connect()) as conn:
            conn.execute("BEGIN IMMEDIATE")
            try:
                today, month = (self._spent_since(conn, scope, start) for start in _window_starts())
                reason = limit_reason(policy, estimate_usd, today, month)
                if reason and not (policy.on_limit == "ask" and confirmed):
                    raise LimitReached(reason)
                conn.execute("INSERT INTO spend VALUES (?, ?, ?, ?, ?, 'reserved')",
                             (execution_id, scope.principal_id, scope.workspace_id, time.time(),
                              estimate_usd if estimate_usd is not None else (policy.per_request_usd or 0.0)))
                conn.execute("COMMIT")
            except BaseException:
                if conn.in_transaction:
                    conn.execute("ROLLBACK")
                raise

    def settle(self, execution_id: str, actual_usd: float) -> None:
        """Replace a reservation with the provider-reported cost."""
        with self._lock, closing(self._connect()) as conn:
            conn.execute("UPDATE spend SET usd=?, state='settled' WHERE execution_id=?", (actual_usd, execution_id))

    def spent(self, scope: Scope) -> tuple[float, float]:
        """(today, this month) in local time, counting unsettled reservations at their estimate."""
        with self._lock, closing(self._connect()) as conn:
            return tuple(self._spent_since(conn, scope, start) for start in _window_starts())

    @staticmethod
    def _spent_since(conn: sqlite3.Connection, scope: Scope, start: float) -> float:
        row = conn.execute("SELECT COALESCE(SUM(usd), 0) FROM spend WHERE principal_id=? AND workspace_id=? AND created >= ?",
                           (scope.principal_id, scope.workspace_id, start)).fetchone()
        return float(row[0])


def _window_starts() -> tuple[float, float]:
    """Start of today and of this month in local time, as epoch seconds.

    mktime with isdst=-1 applies the UTC offset in force at each moment, so windows stay
    correct across daylight-saving changes.
    """
    now = time.localtime()
    day = time.mktime((now.tm_year, now.tm_mon, now.tm_mday, 0, 0, 0, 0, 0, -1))
    month = time.mktime((now.tm_year, now.tm_mon, 1, 0, 0, 0, 0, 0, -1))
    return day, month
