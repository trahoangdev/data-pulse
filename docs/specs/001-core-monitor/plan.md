# Core Dataset Monitor — Implementation Plan

**Status:** Ready for implementation review
**Implements:** [`spec.md`](spec.md)
**Task breakdown:** [`tasks.md`](tasks.md)

## 1. Objective

Implement the complete local source-to-report MVP through small vertical slices,
while keeping the validation core independent from CLI, network and rendering.

## 2. Locked implementation choices

| Concern | Choice |
| --- | --- |
| Language | Python 3.12+ |
| Build backend | Hatchling |
| CLI | Typer |
| Models | Pydantic v2 |
| YAML | ruamel.yaml safe loader |
| HTTP | HTTPX synchronous streaming client |
| CSV record parser | Python standard `csv` module |
| Column/vector engine | Polars |
| XLSX | OpenPyXL read-only, formula/cache dual pass |
| Filesystem lock | `filelock.FileLock` |
| Tests | Pytest |
| Lint/format | Ruff |
| Static typing | Pyright |
| State | Filesystem only |

Dependency ranges are declared in `pyproject.toml`. CI tests the lowest supported
range and current compatible releases. The library does not commit an
application lockfile in MVP.

## 3. Package structure

```text
src/datapulse/
├── __init__.py
├── version.py
├── errors.py
├── cli/
│   ├── app.py
│   ├── output.py
│   └── commands/
│       ├── check.py
│       ├── check_all.py
│       ├── spec.py
│       ├── baseline.py
│       └── version.py
├── orchestration/
│   ├── context.py
│   ├── pipeline.py
│   └── exit_codes.py
├── specs/
│   ├── models.py
│   ├── loader.py
│   ├── canonical.py
│   └── redaction.py
├── sources/
│   ├── models.py
│   ├── base.py
│   ├── http.py
│   └── local.py
├── snapshots/
│   ├── models.py
│   └── store.py
├── tables/
│   ├── models.py
│   ├── values.py
│   └── conversion.py
├── parsers/
│   ├── base.py
│   ├── format_detection.py
│   ├── csv.py
│   └── xlsx.py
├── profiling/
│   ├── models.py
│   └── inference.py
├── rules/
│   ├── protocol.py
│   ├── compiler.py
│   ├── columns.py
│   ├── tables.py
│   ├── references.py
│   └── changes.py
├── references/
│   ├── models.py
│   ├── registry.py
│   └── vn_administrative_units/
├── runs/
│   ├── models.py
│   └── store.py
├── baselines/
│   ├── models.py
│   ├── resolver.py
│   └── store.py
├── reports/
│   ├── models.py
│   ├── ordering.py
│   ├── json.py
│   ├── markdown.py
│   └── github.py
└── state/
    ├── atomic.py
    ├── ids.py
    ├── paths.py
    └── cleanup.py
```

Tests mirror package domains under `tests/unit`, `tests/contract`,
`tests/integration` and `tests/e2e`.

## 4. Dependency direction

```text
CLI
  → Orchestrator
      → Specs / Sources / Snapshots / Parsers / Profiling
      → Rules / References / Baselines
      → Reports / Runs

Rules
  → Tables + Finding models + immutable ValidationContext

Reports
  → Report models only
```

Forbidden dependencies:

* Rules must not import Typer, HTTPX, OpenPyXL or renderers.
* Parsers must not choose exit codes.
* Renderers must not recompute findings/comparisons.
* Baseline store must not parse source files.
* Domain modules must not call `sys.exit`.

## 5. Pipeline

```text
create run
  → load/default/canonicalize specification
  → resolve baseline
  → retrieve source to temporary bytes
  → commit snapshot
  → validate format
  → parse ParsedTable
  → profile schema
  → compile and run validation/reference rules
  → compare with fixed baseline
  → assemble in-memory report
  → write optional Markdown/GitHub output and collect warnings
  → calculate final result/exit
  → persist required JSON
  → finalize run
  → compare-and-set automatic baseline if eligible
```

Expected stage failures skip only stages that lack input. Run finalization and
best-effort reporting continue.

## 6. Core models

All persisted models are strict Pydantic models with explicit schema-version
fields. Internal high-volume table vectors are typed dataclasses.

### Specification

Pydantic discriminated unions mirror
[`contracts/dataset-spec-v1.schema.json`](contracts/dataset-spec-v1.schema.json).
Cross-field validators enforce conditions JSON Schema cannot express cleanly:

* URL user information absent.
* Python codec exists.
* Regex compiles in the Polars/Rust engine.
* Rule columns exist in schema.
* Column-type compatibility for constraints.
* `min <= max`.
* Explicit rule IDs unique.

The JSON Schema is generated/compared in a contract test to prevent Pydantic
drift.

### Parsed table design

```python
@dataclass(frozen=True)
class RawColumn:
    name: str
    raw_text: pl.Series       # String; exact CSV text/canonical XLSX text
    source_kind: pl.Series    # UInt8 SourceKind enum
    null_mask: pl.Series      # Boolean

@dataclass(frozen=True)
class ParsedTable:
    columns: tuple[RawColumn, ...]
    source_rows: pl.Series                    # UInt64
    typed: pl.DataFrame                       # declared converted columns
    conversion_errors: Mapping[str, pl.Series]  # UInt16 ConversionCode
    parser_warnings: tuple[Finding, ...]
```

Invariants:

* Every vector length equals table row count.
* `source_rows` is strictly increasing.
* Original column order is preserved by `columns`.
* Raw vectors are never mutated after construction.
* `typed` uses null at conversion failures; the error vector distinguishes
  source null from failed conversion.
* Extra undeclared columns remain raw and can be profiled/included in
  duplicate-row comparison.

`SourceKind` values:

```text
NULL
TEXT
INTEGER
NUMBER
BOOLEAN
DATE
DATETIME
FORMULA_CACHED
ERROR
```

Canonical XLSX raw text uses JSON-compatible finite numeric text, lowercase
boolean, ISO date/datetime and exact native string.

### Finding

Finding models mirror the report schema. Constructors live beside each domain
and use only codes from `contracts/finding-codes.md`.

### Run and snapshot

Persistent structures follow
[`contracts/filesystem-state-v1.md`](contracts/filesystem-state-v1.md). A run
stores the immutable baseline comparison subset even if Markdown is deleted.

## 7. Specification loader

1. Check byte size before YAML parsing.
2. Configure ruamel safe loader with duplicate-key rejection.
3. Reject alias/merge/tag events before construction.
4. Parse primitive mapping/list/scalar data.
5. Validate Pydantic model.
6. Expand defaults.
7. Perform cross-field validation.
8. Canonicalize to sorted compact JSON.
9. Hash unredacted bytes.
10. Build a separately redacted report view.

Validation errors are flattened to stable field paths and one
`spec.validation_failed` fatal finding.

## 8. Source and snapshot implementation

### HTTP

Use `httpx.Client.stream` with:

* Redirect handling disabled in the client and implemented explicitly to inspect
  every target scheme/count.
* No shared cookie jar.
* TLS verification always true.
* Fixed User-Agent containing DataPulse version.
* Iteration over decoded bytes.
* Incremental SHA-256 and decoded-byte count.

`Content-Length` greater than the limit rejects before body iteration. Actual
decoded bytes are checked for every chunk.

### Local

Resolve/validate regular file, record stat before/after, stream to staging while
hashing and reject detectable mutation.

### Snapshot

Use same-directory staging plus create-new final path. Never expose a snapshot
ID until source and metadata are both committed.

## 9. Format and parser implementation

### Format detection

XLSX requires a valid ZIP containing:

```text
[Content_Types].xml
xl/workbook.xml
```

Encrypted/invalid ZIP is rejected. CSV validation requires successful configured
decoding and CSV reader initialization; binary NUL in decoded input is fatal.

### CSV

Use `csv.reader` because Polars CSV does not expose all physical record
boundaries required by the contract. Track record start as previous
`reader.line_num + 1`; construct column lists and then Polars series.

### XLSX

Open the same immutable snapshot twice:

1. `data_only=False`, `read_only=True`, `keep_links=False` to identify formulas.
2. `data_only=True`, `read_only=True`, `keep_links=False` for cached values.

Iterate selected worksheet coordinates in lockstep. Enforce dimensions while
iterating. A formula coordinate with missing cached value contributes to one
aggregated parser warning.

## 10. Conversion and profiling

Conversion functions are pure vector functions returning typed series and error
codes. They follow `rule-semantics-v1.md`.

Inference follows `inference-policy-v1.md` over complete bounded raw columns.
Profiles preserve column order and use deterministic distinct/example
selection.

## 11. Rule compilation and execution

The compiler converts:

* Inline column constraints into stable generated rule objects.
* Explicit `null_percentage`, `unique_combination`, `duplicate_rows` and
  `reference` rules into protocol implementations.
* Change configuration into comparison rules.

```python
class ValidationRule(Protocol):
    rule_id: str
    rule_type: str

    def validate(
        self,
        table: ParsedTable,
        context: ValidationContext,
    ) -> list[Finding]: ...
```

Execution order:

1. Missing/unexpected columns.
2. Null/type/date-format.
3. Remaining inline column rules.
4. Explicit table rules.
5. References.
6. Changes.

Final report ordering is independent of execution order.

## 12. Reference package

Registry resolves `(name, version)` to immutable packaged metadata/data.
Reference codes are loaded as strings.

M4 cannot close until source, license, version and checksum are approved. Tests
before M4 use a fictional reference fixture and must not claim official status.

## 13. Baselines and state

Implement ID, atomic write and lock utilities once in `state/`. No domain writes
JSON directly.

Baseline resolver returns an immutable `ResolvedBaseline` or `None`. Update uses
the compare-and-set protocol in the filesystem contract.

Runs left `running` after process termination are ignored; no automatic terminal
rewrite occurs in MVP.

## 14. Reporting

Pydantic report models mirror `report-v1.schema.json`. JSON renderer:

* Serializes UTF-8.
* Rejects non-finite numbers.
* Uses deterministic field/model order.
* Persists atomically.

Markdown consumes only `ReportV1`, escapes content and shows bounded evidence.
GitHub writer appends the same rendered content.

Golden reports cover pass, validation failure, fatal source/spec failure and
unexpected internal failure.

## 15. Error taxonomy

```text
ExpectedDomainError
├── SpecificationError
├── SourceError
├── SnapshotError
├── ParseError
├── ProfileError
├── ReferenceError
└── ReportingError
```

Each expected error already carries registered code/stage/severity and safe
details. The orchestrator converts it to a finding.

Unexpected exceptions:

* Generate correlation ID.
* Best-effort internal finding/report.
* Redact default output.
* Return exit 3.
* Re-raise only in internal test/debug boundaries, not CLI normal mode.

## 16. Testing

### Unit

Models, canonicalization, conversion grammar, inference, individual rules,
ordering, exit calculation and atomic path utilities.

### Contract

* JSON schemas parse.
* Pydantic-generated schema stays compatible.
* Examples validate against schemas.
* Every finding code used by source exists in registry.
* Every built-in rule has pass/fail/empty/null/type fixtures.

### Integration

Mock HTTP server, snapshot transaction, CSV/XLSX parsing, state locks, baseline
multi-run flow, renderers and directory checks.

### End-to-end

Scenarios in `acceptance/end-to-end-scenarios.md` run in isolated temporary
working directories with no external network.

### CI matrix

Linux, macOS and Windows on Python 3.12. Linux additionally tests the newest
supported Python release declared by project metadata.

## 17. Implementation sequence

1. M0 contracts, tooling and model skeleton.
2. M1A thin local CSV vertical slice.
3. M1B ParsedTable, inference and all local rules.
4. M2 HTTP and XLSX.
5. M3 baseline/change/Markdown.
6. M4 approved Vietnamese reference artifact.
7. M5 batch/GitHub/demo/release.

No milestone may merge a half-connected subsystem as the only evidence of
completion; each exit condition is end-to-end.

## 18. Migration and compatibility

There is no pre-v1 persisted state migration. Before `v0.1.0`:

* Schema version fields are mandatory.
* Breaking YAML changes require new `spec_version`.
* Breaking report changes require new `report_schema_version`.
* State comparison-subset changes require new `state_schema_version`.
* Inference changes require new policy version.

## 19. Review and milestone gates

M0 implementation may begin after:

* Plan and task ordering are approved.
* Both JSON schemas and golden examples validate.
* Finding registry has no duplicates.
* ParsedTable design is accepted.

M0 may close only after dependency ranges are verified on the declared CI
matrix. This verification is an M0 deliverable, not a prerequisite for creating
the project and CI foundation.

M4 additionally requires approved reference source/license metadata.
