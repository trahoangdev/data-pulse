# DataPulse VN — Core Dataset Monitor Specification

**Status:** Ready for implementation-plan review
**Document version:** 0.3
**Dataset specification version:** `1`
**Report schema version:** `1`
**Last revised:** 2026-07-18

## 1. Summary

DataPulse VN is an open-source, local-first CLI for monitoring public CSV and
XLSX datasets. It retrieves a source, stores immutable source bytes, validates a
declarative data contract, compares the result with an accepted baseline and
produces JSON and Markdown reports suitable for humans and CI.

The initial market is Vietnamese public data. The first country-specific
reference package validates Vietnamese administrative codes.

```bash
datapulse check datasets/population.yaml
```

## 2. Problem

Public datasets frequently change without version history or notice:

* Download links fail.
* Files are replaced in place.
* Required columns disappear.
* Column types change.
* Duplicate or invalid values appear.
* Administrative codes become invalid or outdated.
* Row counts change unexpectedly.

Applications and analyses often detect these problems only after downstream
failure. Existing pipeline-oriented frameworks can require databases,
orchestration infrastructure or Python configuration. DataPulse provides a
small YAML contract and a complete local source-to-report workflow.

## 3. Users

* Civic-technology developers monitoring application inputs.
* Analysts and researchers validating data before analysis.
* Dataset publishers performing pre-publication checks.
* Open-source contributors maintaining rules and reference packages.

## 4. Design principles

1. Configuration over code for normal dataset monitors.
2. Local and CI execution without a hosted service.
3. Deterministic validation for identical source bytes, canonical
   specification, baseline, reference data and DataPulse version.
4. Immutable source evidence and preserved raw values.
5. Bounded, reproducible evidence in every finding.
6. No macro, formula, embedded-object or YAML-code execution.
7. Extensible internals without arbitrary Python in YAML.
8. JSON is the canonical report; Markdown is a derived view.

Runtime timestamps, durations and generated paths are excluded from
byte-for-byte determinism.

## 5. MVP workflow

1. Load and validate a versioned YAML specification.
2. Resolve the accepted baseline before processing the current run.
3. Retrieve an HTTP, HTTPS or local CSV/XLSX source.
4. Commit immutable snapshot bytes and metadata.
5. Validate format and parse the selected table.
6. Build a deterministic schema profile.
7. Run schema, value, table and reference rules.
8. Compare checksum, row count and schema with the baseline.
9. Produce canonical JSON and derived Markdown.
10. Return the documented process exit code.
11. Update the automatic baseline only when the run is eligible.

## 6. MVP capabilities

### Sources and formats

* Direct HTTP and HTTPS.
* Local files for tests, demos and pre-publication checks.
* CSV with explicit encoding/delimiter configuration.
* XLSX with sheet selection and cached formula values.

### Validation

* Required and unexpected columns.
* Nullable and type constraints.
* Unique values and duplicate rows.
* Minimum and maximum values.
* Allowed values and linear-time regex.
* Date/datetime parsing.
* Null-percentage thresholds.
* Multi-column uniqueness.
* Exact Vietnamese administrative-code references.

### Change detection

* Source checksum.
* Row count.
* Added and removed columns.
* Declared and inferred type changes.

### Output and automation

* JSON report schema version `1`.
* Markdown report and GitHub Step Summary.
* Single-spec and directory checks.
* Explicit baseline inspection and acceptance.
* Stable exit codes `0`, `1`, `2` and `3`.

## 7. Functional-requirement index

| ID | Requirement | Authoritative document |
| --- | --- | --- |
| FR-001 | Load specification | [`requirements/01-specification-config.md`](requirements/01-specification-config.md) |
| FR-002 | Retrieve source | [`requirements/02-source-and-snapshots.md`](requirements/02-source-and-snapshots.md) |
| FR-003 | Store immutable snapshot | [`requirements/02-source-and-snapshots.md`](requirements/02-source-and-snapshots.md) |
| FR-004 | Parse CSV/XLSX | [`requirements/03-parsing-and-profiling.md`](requirements/03-parsing-and-profiling.md) |
| FR-005 | Infer/profile schema | [`requirements/03-parsing-and-profiling.md`](requirements/03-parsing-and-profiling.md) |
| FR-006 | Required/unexpected columns | [`requirements/04-validation-rules.md`](requirements/04-validation-rules.md) |
| FR-007 | Column values | [`requirements/04-validation-rules.md`](requirements/04-validation-rules.md) |
| FR-008 | Multi-column constraints | [`requirements/04-validation-rules.md`](requirements/04-validation-rules.md) |
| FR-009 | Reference values | [`requirements/04-validation-rules.md`](requirements/04-validation-rules.md) |
| FR-010 | Baseline comparison | [`requirements/05-baseline-and-change-detection.md`](requirements/05-baseline-and-change-detection.md) |
| FR-011 | Reports | [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md) |
| FR-012 | Exit codes | [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md) |
| FR-013 | GitHub Actions | [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md) |
| FR-014 | Baseline state | [`requirements/05-baseline-and-change-detection.md`](requirements/05-baseline-and-change-detection.md) |
| FR-015 | Directory checks | [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md) |

Security and resource requirements apply across all FRs and are authoritative in
[`requirements/07-security-and-resource-limits.md`](requirements/07-security-and-resource-limits.md).

## 8. Core concepts

### Snapshot

Immutable retrieved bytes plus retrieval metadata. It never contains validation
results, row count or profile data.

### Validation run

One pipeline execution against one canonical specification and, after successful
retrieval, one snapshot. A run may exist without a snapshot or profile when an
earlier stage fails.

### Table profile

Run-derived row count, ordered columns, declared/inferred types, null counts,
unique counts and bounded examples.

### Finding

A stable machine code, stage, severity, message and bounded evidence describing
one validation or operational condition.

### Baseline

An atomic pointer to a completed run used for comparison. Resolution occurs
before the current run and the current run cannot select itself.

## 9. Baseline policy

* Automatic policy is `latest_passing`.
* Retrieval and parsing must succeed.
* Runs with `error` or `fatal` findings are not automatically eligible.
* Warnings do not prevent automatic eligibility.
* A parsed run with ordinary errors may be accepted explicitly.
* Fatal/internal runs can never be accepted.
* A failed current run never replaces the existing baseline.
* Baseline updates are serialized per dataset.

## 10. Severity and exit codes

| Severity | Meaning |
| --- | --- |
| `info` | Informational state or change |
| `warning` | Review recommended |
| `error` | Non-fatal contract or comparison failure |
| `fatal` | A required pipeline stage cannot continue |

| Exit | Meaning |
| --- | --- |
| `0` | No error/fatal findings |
| `1` | One or more non-fatal errors, or warnings with `--fail-on warning` |
| `2` | Fatal specification/source/state/format/parse/report failure |
| `3` | Unexpected internal DataPulse failure |

Exit-code precedence is `3 > 2 > 1 > 0`.

## 11. MVP non-goals

* Accounts, RBAC or hosted multi-tenancy.
* Distributed workers or streaming.
* Database source connectors.
* PDF extraction, OCR or browser automation.
* Automatic source-data correction.
* AI-generated rules.
* Arbitrary Python execution from YAML.
* Notifications or mobile application.
* Dashboard behavior as part of the core monitor requirements or release gate.
  The optional dashboard is a separate consumer feature specified in
  [`../002-dashboard/README.md`](../002-dashboard/README.md) and is not part of
  the core MVP release gate.
* SQLite/PostgreSQL state.
* Custom rule plugin loading.

## 12. Technology

* Python 3.12+.
* Typer, Pydantic, HTTPX, Polars, OpenPyXL and ruamel.yaml.
* Pytest, Ruff and Pyright.
* Hatchling packaging.
* Filesystem state for MVP.
* GitHub Actions compatibility.

Exact implementation choices and module boundaries are defined in
[`plan.md`](plan.md).

## 13. Milestones

### M0 — Foundation and contracts

Repository, packaging, CI, schemas, model skeletons and golden examples.

### M1A — Minimal local CSV vertical slice

YAML → local CSV → snapshot → required/type validation → JSON → exit code.

### M1B — Parsing, profiling and rule completion

Raw/typed table representation, deterministic inference and remaining table
rules.

### M2 — HTTP and XLSX

Safe streaming retrieval, XLSX parsing and resource limits.

### M3 — Baseline and change detection

Run state, baseline lifecycle, comparisons and Markdown.

### M4 — Vietnamese references

Versioned, checksummed, licensed administrative reference data.

### M5 — Batch, GitHub Actions and release

Deterministic directory checks, Step Summary, demo and `v0.1.0`.

## 14. Resolved MVP decisions

1. Column matching is exact and case-sensitive.
2. No implicit trimming or case folding.
3. Empty and whitespace-only strings are null by default.
4. Raw evidence is separate from typed values.
5. CSV encoding and delimiter are explicit.
6. XLSX uses cached formulas and never evaluates expressions.
7. Identifiers and reference codes are strings.
8. Report samples default to 20 and complete rows are excluded.
9. JSON and YAML contracts are versioned independently.
10. Local source paths are specification-relative.
11. State and report paths are CLI-working-directory-relative.
12. Batch processing is sequential in MVP.
13. Canonical JSON is required; Markdown is derived.
14. Automatic baseline requires no error/fatal findings.

## 15. Definition of MVP complete

The MVP is complete only when a user can:

1. Install DataPulse.
2. describe a CSV/XLSX dataset in YAML.
3. Retrieve or select the dataset.
4. Validate schema and values.
5. Compare with an accepted baseline.
6. Receive versioned JSON and Markdown reports.
7. Fail CI on contract violations.
8. Validate Vietnamese administrative codes.
9. Inspect and accept baseline state.
10. Check a directory deterministically.
11. Reproduce the documented end-to-end scenarios.

Every acceptance criterion must map to a named automated test in
[`acceptance/traceability.md`](acceptance/traceability.md).

## 16. Historical note

The previous detailed monolith is archived at
[`archive/spec-v0.2-monolith.md`](archive/spec-v0.2-monolith.md). It is retained
for audit only and is not an implementation source.
