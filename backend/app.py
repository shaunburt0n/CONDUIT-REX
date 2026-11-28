"""Local shell API. Provider integration and persistence are not implemented."""
import os
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .rex import RexLog

VERSION = "0.0.1"
FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


def data_dir() -> Path:
    root = Path(os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state")
    return Path(os.environ.get("CONDUIT_DATA_DIR") or root / "Conduit")


def create_app(directory: Path | None = None) -> FastAPI:
    app = FastAPI(title="CONDUIT", version=VERSION, docs_url=None, redoc_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
    rex = RexLog(directory if directory is not None else data_dir())

    @app.get("/api/status")
    def status():
        return {"version": VERSION, "mode": "shell", "provider_configured": False, "rex_schema": 1}

    @app.post("/api/shell/check")
    def shell_check(request: Request):
        origin = request.headers.get("origin")
        if origin and origin != str(request.base_url).rstrip("/"):
            raise HTTPException(403, "Cross-origin execution is not allowed")
        if request.headers.get("content-type", "").split(";")[0].strip() != "application/json":
            raise HTTPException(415, "Use application/json")
        start = perf_counter()
        execution_id = str(uuid4())
        message = {"id": str(uuid4()), "schema_version": 1, "origin": "local", "kind": "text",
                   "execution_id": execution_id, "text": "Local execution check passed. No inference was used."}
        event = {"schema_version": 1, "event_id": str(uuid4()), "execution_id": execution_id,
                 "timestamp": datetime.now(timezone.utc).isoformat(), "route": "local",
                 "operation": "shell.check", "status": "success", "duration_ms": round((perf_counter() - start) * 1000, 3),
                 "provider_calls": 0, "inference_cost_usd": 0}
        try:
            rex.append(event)
        except OSError as exc:
            raise HTTPException(503, "Local REX log could not be written") from exc
        return {"message": message, "rex_event_id": event["event_id"]}

    app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
    return app


app = create_app()
