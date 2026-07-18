"""Static export adapter for Next.js RSC asset paths."""

from __future__ import annotations

from starlette.exceptions import HTTPException
from starlette.responses import Response
from starlette.staticfiles import StaticFiles
from starlette.types import Scope


class DashboardStaticFiles(StaticFiles):
    """Serve exported pages and translate Next.js dotted RSC paths."""

    async def get_response(self, path: str, scope: Scope) -> Response:
        try:
            response = await super().get_response(path, scope)
            if response.status_code != 404:
                return response
        except HTTPException as error:
            if error.status_code != 404:
                raise

        parts = path.replace("\\", "/").split("/")
        filename = parts[-1] if parts else ""
        suffix = ".__PAGE__.txt"
        if not filename.startswith("__next.") or not filename.endswith(suffix):
            raise HTTPException(status_code=404)

        directory = filename.removesuffix(suffix)
        translated = "/".join([*parts[:-1], directory, "__PAGE__.txt"])
        return await super().get_response(translated, scope)
