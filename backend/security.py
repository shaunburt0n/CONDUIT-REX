"""Request gate and browser security headers (threat model S2, S3, S5).

One middleware protects every /api/* route by default, so a new endpoint cannot forget a check:
  - state-changing requests must come from CONDUIT's own page (Origin) and send JSON;
  - every request must carry the per-launch token in the X-Conduit-Token header. A header, not
    a cookie: browsers share cookies between all ports on 127.0.0.1, so any other local server
    the browser visits would receive a cookie. The page keeps the token in sessionStorage, which
    is private to CONDUIT's own origin (scheme, host and port).
Every response carries a strict Content-Security-Policy and related headers.
"""
import hmac

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from .contracts import Scope

TOKEN_HEADER = "X-Conduit-Token"
SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}
SECURITY_HEADERS = {
    "Content-Security-Policy": ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
                                "connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; "
                                "frame-ancestors 'none'"),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Cross-Origin-Resource-Policy": "same-origin",
}


def token_matches(supplied: str | None, expected: str) -> bool:
    return supplied is not None and hmac.compare_digest(supplied.encode(), expected.encode())


def _refuse(status: int, detail: str) -> JSONResponse:
    return JSONResponse({"detail": detail}, status_code=status)


class SecurityMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, session_token: str):
        super().__init__(app)
        self._token = session_token

    async def dispatch(self, request: Request, call_next):
        response = await self._gate(request, call_next)
        for name, value in SECURITY_HEADERS.items():
            response.headers.setdefault(name, value)
        if request.url.path.startswith("/api/"):
            response.headers.setdefault("Cache-Control", "no-store")
        return response

    async def _gate(self, request: Request, call_next):
        path = request.url.path
        if not path.startswith("/api/"):
            return await call_next(request)
        if request.method not in SAFE_METHODS:
            origin = request.headers.get("origin")
            if origin and origin != str(request.base_url).rstrip("/"):
                return _refuse(403, "Cross-origin requests are not allowed")
            if request.headers.get("content-type", "").split(";")[0].strip().lower() != "application/json":
                return _refuse(415, "Use application/json")
        if not token_matches(request.headers.get(TOKEN_HEADER), self._token):
            return _refuse(401, "Not signed in. Restart CONDUIT to open a new session.")
        # The single local identity; replaced by the authenticated principal if remote access is added.
        request.state.scope = Scope()
        return await call_next(request)
