"""Profile view models."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ColumnProfile(BaseModel):
    """Deterministic profile for one original column."""

    model_config = ConfigDict(extra="forbid")

    name: str
    inferred_type: str
    null_count: int = Field(ge=0)
    unique_count: int = Field(ge=0)
    examples: list[str] = Field(default_factory=list)


class TableProfile(BaseModel):
    """Dataset profile used by reports and comparisons."""

    model_config = ConfigDict(extra="forbid")

    row_count: int = Field(ge=0)
    column_count: int = Field(ge=0)
    columns: list[ColumnProfile]
