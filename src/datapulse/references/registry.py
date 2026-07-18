"""Packaged reference registry."""

from __future__ import annotations

from datapulse.references.models import ReferenceMetadata


class ReferenceRegistry:
    """Resolve packaged immutable reference artifacts."""

    def list(self) -> tuple[ReferenceMetadata, ...]:
        """Return available reference metadata."""

        return ()
