"""Producer JSON Schema and golden example checks."""

# pyright: reportUnknownArgumentType=false, reportUnknownVariableType=false

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
FEATURE = ROOT / "docs" / "specs" / "001-core-monitor"


def test_report_golden_examples_validate() -> None:
    schema = json.loads((FEATURE / "contracts" / "report-v1.schema.json").read_text())
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for path in sorted((FEATURE / "examples").glob("report-*.json")):
        value = json.loads(path.read_text(encoding="utf-8"))
        assert list(validator.iter_errors(value)) == [], path.name


def test_dataset_schema_is_valid_draft_2020_12() -> None:
    schema = json.loads((FEATURE / "contracts" / "dataset-spec-v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
