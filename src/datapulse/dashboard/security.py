"""Dashboard response and mutation security."""

from __future__ import annotations

import base64
import hashlib
import re
from collections.abc import Awaitable, Callable
from pathlib import Path

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

INLINE_SCRIPT = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.DOTALL | re.IGNORECASE)


def inline_script_hashes(static_directory: Path) -> tuple[str, ...]:
    """Return CSP hashes for every inline bootstrap script in the static export."""

    hashes: set[str] = set()
    for html_file in static_directory.rglob("*.html"):
        document = html_file.read_text(encoding="utf-8")
        for script in INLINE_SCRIPT.findall(document):
            digest = hashlib.sha256(script.encode()).digest()
            hashes.add(f"'sha256-{base64.b64encode(digest).decode()}'")
    return tuple(sorted(hashes))


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Apply restrictive headers to local dashboard responses."""

    def __init__(self, app: ASGIApp, script_hashes: tuple[str, ...] = ()) -> None:
        super().__init__(app)
        self._script_hashes = " ".join(script_hashes)

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-Frame-Options"] = "DENY"
        if request.url.path.startswith("/api/"):
            response.headers["Content-Security-Policy"] = (
                "default-src 'none'; frame-ancestors 'none'"
            )
        else:
            script_sources = "'self'"
            if self._script_hashes:
                script_sources = f"{script_sources} {self._script_hashes}"
            response.headers["Content-Security-Policy"] = (
                f"default-src 'self'; script-src {script_sources}; "
                "style-src 'self' 'unsafe-inline'; "
                "img-src 'self' data:; font-src 'self'; connect-src 'self'; frame-ancestors 'none'"
            )
        return response
