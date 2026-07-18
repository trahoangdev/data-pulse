"""Parsed table model skeleton."""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import polars as pl


class SourceKind(IntEnum):
    """Origin kind for one raw logical cell."""

    EMPTY = 0
    TEXT = 1
    NUMBER = 2
    BOOLEAN = 3
    DATE = 4
    DATETIME = 5
    FORMULA_CACHE = 6


class ConversionCode(IntEnum):
    """Typed conversion result per cell."""

    OK = 0
    NULL = 1
    INVALID = 2
    NON_FINITE = 3
    OVERFLOW = 4


@dataclass(frozen=True, slots=True)
class ParsedTable:
    """Raw/typed vectors shared by profiling and rules."""

    columns: tuple[str, ...]
    raw: pl.DataFrame
    typed: pl.DataFrame
    source_rows: pl.Series
    source_kind: pl.DataFrame
    conversion_errors: pl.DataFrame
