"""Reference artifact metadata."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ReferenceMetadata(BaseModel):
    """Checksummed reference artifact identity."""

    model_config = ConfigDict(extra="forbid")

    reference_id: str
    version: str
    sha256: str
    source: str
    license: str
