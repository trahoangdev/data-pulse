# Run, Finding and Comparison Requirements

**Owns:** DFR-005 and DFR-006

## DFR-005 — Inspect a run and its findings

Run detail renders structured fields from canonical `report-v1`. It must not
render report-controlled strings as HTML or executable Markdown.

The Summary tab shows result, exit code, timestamps, source metadata, snapshot
checksum when available, baseline context and finding counts.

The Findings tab supports:

* Severity, stage, code, rule and column filters.
* Deterministic core finding order as the default order.
* Bounded samples and source-row evidence already present in the report.
* Copy actions for finding code, rule ID, run ID and safe report path.
* Explicit empty state when no findings match.

The Raw report tab uses a read-only structured JSON viewer with collapsed large
arrays. It receives the redacted canonical report and offers download of that
report only.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-005-AC-01 | All four core golden result types render without semantic changes. |
| DFR-005-AC-02 | Summary values and counts match the canonical report. |
| DFR-005-AC-03 | Default finding order matches report order. |
| DFR-005-AC-04 | Each finding filter and combined filters produce correct rows. |
| DFR-005-AC-05 | Finding samples remain bounded and preserve source-row values. |
| DFR-005-AC-06 | User-controlled strings are rendered as text, never HTML/Markdown. |
| DFR-005-AC-07 | Copy actions expose only documented safe values. |
| DFR-005-AC-08 | Raw view/download returns the same redacted report payload. |
| DFR-005-AC-09 | Run-not-found and malformed-report states are recoverable. |

## DFR-006 — Visualize profile and comparisons

Profile and comparison views include:

* Row/column counts and ordered column profiles.
* Declared and inferred types.
* Null, unique and bounded example counts.
* Checksum and row-count comparison.
* Added, removed, reordered and type-changed columns.
* Accessible history charts with equivalent data tables.

Comparison fields marked not evaluated remain visibly unavailable. Percentage
threshold decisions are displayed from the report rather than recalculated in
JavaScript.

Charts use the same semantic values as tables, provide text summaries and do
not rely on animation to communicate a result.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-006-AC-01 | Profile preserves canonical column order and exact names. |
| DFR-006-AC-02 | Declared/inferred types and counts match report fields. |
| DFR-006-AC-03 | Every comparison category renders added/removed/reordered/type changes correctly. |
| DFR-006-AC-04 | Not-evaluated comparisons never appear as unchanged or zero. |
| DFR-006-AC-05 | Displayed thresholds use report decisions without client recomputation. |
| DFR-006-AC-06 | Each chart has a keyboard-reachable equivalent data table. |
| DFR-006-AC-07 | Reduced-motion preference disables non-essential chart motion. |
