"""Strict specification model skeletons."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    """Base model that rejects unknown configuration."""

    model_config = ConfigDict(extra="forbid")


class DatasetIdentity(StrictModel):
    """Human and machine dataset identity."""

    id: str = Field(pattern=r"^[a-z0-9][a-z0-9-]{0,62}$")
    name: str = Field(min_length=1)
    description: str | None = None
    owner: str | None = None
    tags: list[str] = Field(default_factory=list)


class LocalSource(StrictModel):
    """Local source discriminator scaffold."""

    type: Literal["local"]
    format: Literal["csv", "xlsx"]
    path: str


class HttpSource(StrictModel):
    """HTTP source discriminator scaffold."""

    type: Literal["http"]
    format: Literal["csv", "xlsx"]
    url: str


class DatasetSpecification(StrictModel):
    """Root dataset specification skeleton."""

    spec_version: Literal["1"]
    dataset: DatasetIdentity
    source: LocalSource | HttpSource = Field(discriminator="type")
    parser: dict[str, object]
    schema_definition: dict[str, object] = Field(alias="schema")
    rules: list[dict[str, object]] = Field(default_factory=list[dict[str, object]])
    change_detection: dict[str, object] = Field(default_factory=dict)
    reporting: dict[str, object] = Field(default_factory=dict)
