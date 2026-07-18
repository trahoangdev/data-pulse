"""Specification loading boundary."""

from __future__ import annotations

from pathlib import Path

from datapulse.specs.models import DatasetSpecification


class SpecificationLoader:
    """Load and validate safe YAML specifications."""

    def load(self, path: Path) -> DatasetSpecification:
        """Load one specification from disk."""

        raise NotImplementedError("Safe YAML loading is implemented in M1A.")
