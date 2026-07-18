"""Validate documentation links, acceptance mappings, and ordered task IDs."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "docs" / "specs"


@dataclass(frozen=True)
class FeatureCheck:
    name: str
    acceptance_pattern: str
    task_pattern: str
    final_task: int


FEATURES = (
    FeatureCheck(
        name="001-core-monitor",
        acceptance_pattern=r"\b(?:FR-\d{3}|SEC)-AC-\d{2}\b",
        task_pattern=r"^- \[ \] T(\d{3})\b",
        final_task=155,
    ),
    FeatureCheck(
        name="002-dashboard",
        acceptance_pattern=r"\bDFR-\d{3}-AC-\d{2}\b",
        task_pattern=r"^- \[ \] D(\d{3})\b",
        final_task=112,
    ),
)

MARKDOWN_LINK = re.compile(r"\[[^\]]*]\(([^)]+)\)")
TEST_NAME = re.compile(r"`(test_[a-z0-9_]+)`")


def check_links() -> list[str]:
    errors: list[str] = []
    for document in SPECS.rglob("*.md"):
        text = document.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip("<>")
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            relative = target.split("#", maxsplit=1)[0]
            if relative and not (document.parent / relative).resolve().exists():
                errors.append(f"{document.relative_to(ROOT)}: broken link {target}")
    return errors


def check_feature(feature: FeatureCheck) -> list[str]:
    errors: list[str] = []
    root = SPECS / feature.name
    requirement_text = "\n".join(
        path.read_text(encoding="utf-8") for path in (root / "requirements").glob("*.md")
    )
    traceability = (root / "acceptance" / "traceability.md").read_text(encoding="utf-8")
    tasks_text = (root / "tasks.md").read_text(encoding="utf-8")

    declared = re.findall(feature.acceptance_pattern, requirement_text)
    traced = re.findall(feature.acceptance_pattern, traceability)
    test_names = TEST_NAME.findall(traceability)
    task_ids = [int(value) for value in re.findall(feature.task_pattern, tasks_text, re.MULTILINE)]

    if len(declared) != len(set(declared)):
        errors.append(f"{feature.name}: duplicate declared acceptance IDs")
    if len(traced) != len(set(traced)):
        errors.append(f"{feature.name}: duplicate traced acceptance IDs")
    if set(declared) != set(traced):
        errors.append(f"{feature.name}: requirement/traceability acceptance mismatch")
    if len(test_names) != len(set(test_names)) or len(test_names) != len(traced):
        errors.append(f"{feature.name}: test-name mapping is not one-to-one")
    if task_ids != list(range(1, feature.final_task + 1)):
        errors.append(f"{feature.name}: ordered task sequence is invalid")
    return errors


def main() -> int:
    errors = check_links()
    for feature in FEATURES:
        errors.extend(check_feature(feature))
    if errors:
        print("\n".join(errors))
        return 1
    print("Documentation checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
