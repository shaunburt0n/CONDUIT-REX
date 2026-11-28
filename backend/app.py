"""Local shell API. Provider integration and persistence are not implemented."""
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .contracts import REX_SCHEMA
from .execution import ExecutionFailed, Executor
from .rex import RexLog

VERSION = "0.0.1"
FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


def data_dir() -> Path:
    root = Path(os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state")
    return Path(os.environ.get("CONDUIT_DATA_DIR") or root / "Conduit")


def create_app(directory: Path | None = None) -> FastAPI:
    app = FastAPI(title="CONDUIT", version=VERSION, docs_url=None, redoc_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
    executor = Executor(RexLog(directory if directory is not None else data_dir()))

    @app.get("/api/status")
    def status():
        return {"version": VERSION, "mode": "shell", "provider_configured": False, "rex_schema": REX_SCHEMA}

    @app.post("/api/shell/check")
    def shell_check(request: Request):
        origin = request.headers.get("origin")
        if origin and origin != str(request.base_url).rstrip("/"):
            raise HTTPException(403, "Cross-origin execution is not allowed")
        if request.headers.get("content-type", "").split(";")[0].strip() != "application/json":
            raise HTTPException(415, "Use application/json")
        try:
            result = executor.run_local("shell.check", lambda: "Local execution check passed. No inference was used.")
        except ExecutionFailed as exc:
            raise HTTPException(500, "Local execution check failed") from exc
        return {"message": result.message.model_dump(), "rex_event_id": result.event.event_id,
                "rex_logged": result.rex_logged}

    app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
    return app


app = create_app()
