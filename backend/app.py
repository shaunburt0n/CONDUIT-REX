"""Local shell API. Provider integration and conversation persistence are not implemented."""
import os
import secrets
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .budget import BudgetPolicy
from .contracts import REX_SCHEMA
from .credentials import REDACTOR, install_log_redaction
from .execution import ExecutionFailed, Executor
from .ledger import Ledger, RequestConflict, RequestInProgress
from .rex import RexLog
from .security import SecurityMiddleware

VERSION = "0.0.3"
FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


def data_dir() -> Path:
    root = Path(os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state")
    return Path(os.environ.get("CONDUIT_DATA_DIR") or root / "Conduit")


class CheckRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    # Client-generated ID; repeating it returns the stored result instead of running again.
    request_id: str | None = Field(default=None, min_length=8, max_length=128)


def create_app(directory: Path | None = None, session_token: str | None = None) -> FastAPI:
    """Build the app. session_token is the per-launch secret; one is generated if not given."""
    root = directory if directory is not None else data_dir()
    token = session_token or secrets.token_urlsafe(32)
    install_log_redaction()
    REDACTOR.add(token)
    executor = Executor(RexLog(root), Ledger(root / "ledger" / "ledger.sqlite3"),
                        BudgetPolicy.load(root / "config" / "budget.json"))

    app = FastAPI(title="CONDUIT", version=VERSION, docs_url=None, redoc_url=None, openapi_url=None)
    # Middleware runs outermost-last: TrustedHost (DNS rebinding) first, then the security gate.
    app.add_middleware(SecurityMiddleware, session_token=token)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])

    @app.get("/api/status")
    def status():
        return {"version": VERSION, "mode": "shell", "provider_configured": False, "rex_schema": REX_SCHEMA}

    @app.get("/api/budget")
    def budget(request: Request):
        try:
            today, month = executor.spent(request.state.scope)
        except Exception as exc:  # ledger unreadable: show as unavailable rather than as $0
            raise HTTPException(503, "Spending ledger unavailable") from exc
        return {"limits": executor.budget.model_dump(), "spent": {"today_usd": today, "month_usd": month}}

    @app.post("/api/shell/check")
    def shell_check(request: Request, body: CheckRequest | None = None):
        try:
            result = executor.run_local(request.state.scope, "shell.check",
                                        lambda: "Local execution check passed. No inference was used.",
                                        request_id=body.request_id if body else None)
        except RequestInProgress as exc:
            raise HTTPException(409, "This request is already running") from exc
        except RequestConflict as exc:
            raise HTTPException(409, "This request ID was already used for a different operation") from exc
        except ExecutionFailed as exc:
            raise HTTPException(500, "Local execution check failed") from exc
        return result.payload()

    app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
    return app
