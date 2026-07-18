# Reporting and CLI Requirements

**Owns:** FR-011, FR-012, FR-013 and FR-015
**Report contract:** [`../contracts/report-v1.schema.json`](../contracts/report-v1.schema.json)
**Finding codes:** [`../contracts/finding-codes.md`](../contracts/finding-codes.md)

## FR-011 — Reports

JSON report version `1` is canonical. Markdown is rendered from the in-memory
canonical model and never recomputes validation.

Output path:

```text
<output-directory>/<dataset-id>/<run-id>.json
<output-directory>/<dataset-id>/<run-id>.md
```

When no valid dataset/reporting configuration exists:

```text
.datapulse/reports/_invalid/<run-id>.json
```

### Required behavior

* UTF-8 JSON with standard booleans/nulls.
* No `NaN` or infinity JSON tokens.
* ISO-8601 source dates/datetimes.
* UTC runtime timestamps with `Z`.
* Nullable snapshot/profile/baseline/comparison sections on early failure.
* Stable finding order: severity, pipeline stage, rule ID, column, first row.
* Severity order: fatal, error, warning, info.
* Pipeline-stage order follows the finding-code registry.
* Unicode code-point ordering for remaining textual keys.
* Source-order samples.
* Collision-resistant filenames that are never overwritten.
* Markdown/HTML escaping of user-controlled values.
* No complete rows.
* `sample_limit` range 0 through 100.
* Best-effort fatal report generation.

Canonical JSON persistence is required. Its failure is fatal. Markdown or GitHub
summary delivery failure is a warning. JSON remains authoritative for optional
delivery warnings.

### Summary result

| Result | Condition |
| --- | --- |
| `PASSED` | Exit 0, no warnings |
| `PASSED_WITH_WARNINGS` | Exit 0, one or more warnings |
| `FAILED` | Exit 1 |
| `FATAL` | Exit 2 |
| `INTERNAL_ERROR` | Exit 3 |

`--fail-on warning` changes exit/result but never finding severities.

## FR-012 — Exit codes

| Exit | Meaning |
| --- | --- |
| `0` | No error/fatal findings |
| `1` | Non-fatal errors or fail-on-warning |
| `2` | Expected fatal specification/source/state/format/parse/report failure |
| `3` | Unexpected internal implementation failure |

Precedence is fixed at `3 > 2 > 1 > 0`. Expected invalid inputs never emit a
traceback unless `--debug` is requested.

## CLI commands

```bash
datapulse spec validate <spec>
datapulse check <spec>
datapulse check <spec> --source-file <path>
datapulse check <spec> --fail-on warning
datapulse check-all <directory>
datapulse baseline show <dataset-id>
datapulse baseline accept <dataset-id> <run-id>
datapulse version
```

General behavior:

* Non-interactive and CI-safe.
* Concise summary on stdout; diagnostics on stderr.
* No expected-failure traceback without `--debug`.
* Debug output still redacts credentials.
* Color disabled for non-TTY or `NO_COLOR`.
* Stable output ordering across supported platforms.
* Source override changes only effective source type/location.
* Override preserves format/parser/schema/rules/change/reporting.
* Configured and effective source are both recorded.

## FR-013 — GitHub Actions

When `$GITHUB_STEP_SUMMARY` names a writable file, DataPulse appends escaped
Markdown. Failure produces a warning and does not replace successful JSON
output.

The documented workflow uploads reports only, not snapshots.

## FR-015 — Directory checks

* Recursively discover exact lowercase `.yaml` and `.yml`.
* Do not follow directory symlinks.
* Normalize separators to `/`.
* Sort by Unicode code point without locale/case folding.
* Run sequentially in MVP.
* Continue after each dataset failure.
* Batch exit is highest per-run precedence.
* Print a summary for every spec/run/result/report path.
* No discovered spec returns exit 2.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-011-AC-01 | Passed, failed, fatal and internal reports validate against schema version 1. |
| FR-011-AC-02 | Early failures use nullable/not-evaluated sections rather than omitting required fields. |
| FR-011-AC-03 | Finding and sample order is stable. |
| FR-011-AC-04 | JSON rejects non-standard numeric values. |
| FR-011-AC-05 | Report filenames never overwrite same-second runs. |
| FR-011-AC-06 | Markdown escapes source-controlled HTML/Markdown. |
| FR-011-AC-07 | `sample_limit: 0` omits raw samples. |
| FR-011-AC-08 | Canonical JSON failure is fatal; optional-output failure is warning. |
| FR-012-AC-01 | Exit matrix and precedence are exact. |
| FR-012-AC-02 | `--fail-on warning` does not mutate severities/baseline eligibility. |
| FR-012-AC-03 | Expected failures do not print traceback by default. |
| FR-013-AC-01 | GitHub summary is appended and escaped when available. |
| FR-013-AC-02 | Missing/unwritable summary is non-fatal warning. |
| FR-015-AC-01 | Discovery/filter/order is deterministic across platforms. |
| FR-015-AC-02 | Directory symlink cycles are not followed. |
| FR-015-AC-03 | One failure does not stop later specs. |
| FR-015-AC-04 | Batch exit uses highest precedence. |
| FR-015-AC-05 | Empty/no-spec directory returns exit 2. |
