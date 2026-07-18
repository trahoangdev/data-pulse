# DataPulse VN — Core Dataset Monitor Specification (Archived Monolith)

> Historical snapshot of specification version 0.2 before document
> decomposition. This file is non-normative. The authoritative document map is
> `../README.md`.

**Status:** Draft for implementation review
**Version:** 0.2
**Last revised:** 2026-07-18
**Project type:** Open-source data quality monitoring
**Primary interface:** CLI
**Initial market:** Vietnamese public datasets
**Future scope:** International datasets and self-hosted dashboard

---

## 1. Project summary

DataPulse VN is an open-source tool that monitors public datasets and detects common availability, structural and data-quality problems.

A user defines a dataset in a YAML configuration file. DataPulse retrieves the
dataset, creates a snapshot, runs validation rules, compares the result with an
accepted baseline and generates machine-readable and human-readable reports.

The first version supports CSV and XLSX files accessible over HTTP or HTTPS,
plus local file paths for tests and demos.

Example workflow:

```bash
datapulse check datasets/population.yaml
```

Expected output:

```text
Dataset: Vietnam Population by Province
Source: https://example.gov.vn/population.xlsx

✓ Source is reachable
✓ File format is valid
✓ Required columns are present
✗ 3 invalid administrative codes
⚠ Row count decreased by 21.4%
⚠ Column "population_total" changed type

Result: FAILED
Report: .datapulse/reports/vietnam-province-population/<run-id>.json
```

---

## 2. Problem statement

Public datasets commonly experience the following problems:

* Download links become unavailable.
* Files are replaced without version history.
* Column names or data types change unexpectedly.
* Required columns disappear.
* Duplicate records appear.
* Administrative codes are invalid or outdated.
* Dates and numbers use inconsistent formats.
* Dataset size changes significantly without explanation.
* Users discover these problems only after their applications fail.

Existing data-validation frameworks are often designed for internal data pipelines. They may require complex infrastructure, database access or extensive Python configuration.

DataPulse focuses on public files and should be usable through a small declarative YAML configuration.

---

## 3. Product vision

DataPulse should become a lightweight monitoring layer for open-data ecosystems.

The project should allow:

* Developers to detect changes before their applications break.
* Researchers to assess whether a dataset is still usable.
* Civic technology organizations to monitor important public information.
* Dataset publishers to validate files before publication.
* Contributors to add country-specific validation packages.

The long-term direction is:

```text
Source monitoring
    ↓
Data validation
    ↓
Version history
    ↓
Change explanation
    ↓
Community-maintained data contracts
```

---

## 4. Design principles

### 4.1 Configuration over code

A normal dataset monitor should be configurable through YAML without writing Python.

### 4.2 Local-first execution

The CLI must run locally and in CI without requiring a hosted DataPulse service.

### 4.3 Reproducible results

Validation results must be reproducible under the complete input conditions
defined in Section 4.8.

### 4.4 Extensible rule system

Core rules should be built in, while custom rules can be added through Python plugins later.

### 4.5 Evidence-based findings

Every warning or error must contain enough context for a user to understand and reproduce it.

Bad finding:

```text
Invalid data detected.
```

Good finding:

```text
Column "province_code" contains 3 invalid values.
Rows: 12, 48, 91
Values: "999", "HN01", null
```

### 4.6 Safe monitoring

DataPulse must not execute code embedded in downloaded files or evaluate Excel macros.

### 4.7 Preserve source evidence

DataPulse must preserve raw source values and must not silently rewrite the
downloaded file. Type conversion used for validation must not replace the raw
value used in findings and reports.

This is especially important for identifiers such as Vietnamese administrative
codes. A source value such as `"01"` must not become `"1"` merely because it can
be interpreted as an integer.

For XLSX formulas, the MVP logical value is the cached result. The formula
expression remains only in the immutable snapshot and is not copied into
reports.

### 4.8 Deterministic core, variable runtime metadata

Given the same source bytes, canonical specification, baseline, reference-data
version and DataPulse version, the following output must be deterministic:

* Parsed logical values
* Inferred schema
* Findings
* Finding order
* Finding samples
* Change comparison
* Exit code

Retrieval timestamps, elapsed time, generated paths and other runtime metadata
may differ between runs. These fields are not part of byte-for-byte
determinism.

### 4.9 Normative language

The terms **must**, **must not**, **should** and **may** are normative:

* **Must** and **must not** define requirements for MVP conformance.
* **Should** defines the recommended default unless an implementation constraint
  is documented.
* **May** defines optional behavior that must not change required behavior.

---

## 5. Target users

### Persona A — Civic technology developer

Maintains an application that imports public CSV or Excel files.

Needs:

* Notification when a file changes.
* Detection of breaking schema changes.
* Reports suitable for CI pipelines.

### Persona B — Data analyst or researcher

Downloads public datasets manually.

Needs:

* Validation before beginning analysis.
* Comparison with previous versions.
* Clear descriptions of quality issues.

### Persona C — Dataset publisher

Publishes datasets periodically.

Needs:

* Pre-publication quality checks.
* A reusable data contract.
* Reports that can be attached to releases.

### Persona D — Open-source contributor

Wants to contribute validation knowledge.

Needs:

* Simple rule interfaces.
* Test fixtures.
* Documentation for adding rules and reference datasets.

---

## 6. MVP scope

The MVP must support this complete workflow:

1. Read a YAML dataset specification.
2. Retrieve a CSV or XLSX file through HTTP, HTTPS or a local path.
3. Save the file as an immutable local snapshot.
4. Extract basic file metadata.
5. Load tabular data.
6. Run configured validation rules.
7. Compare the current run with the current accepted baseline.
8. Produce JSON and Markdown reports.
9. Return an appropriate process exit code.
10. Run without modification in GitHub Actions.

### Supported formats

* CSV
* XLSX

### Supported source types

* Direct HTTP URL
* Direct HTTPS URL
* Local file path for testing, demos and pre-publication checks

### Initial checks and validation rules

Pipeline checks:

* Source availability
* HTTP status
* Maximum download size
* Expected file format

Table validation rules:

* Required columns
* Unexpected columns
* Column type
* Null percentage
* Unique columns
* Duplicate rows
* Allowed values
* Regex pattern
* Numeric range
* Date parsing
* Vietnamese administrative-code reference validation

Change checks:

* Row-count change
* Schema change
* File checksum change

---

## 7. Explicit non-goals for MVP

The following features must not be included in the first release:

* User accounts
* Role-based access control
* Cloud-hosted multi-tenant service
* Distributed workers
* Real-time streaming data
* Database source connectors
* PDF table extraction
* OCR
* AI-generated validation rules
* Automatic correction of source data
* Mobile application
* Complex JavaScript dashboard
* Arbitrary Python execution from YAML
* Browser automation for sources requiring interactive login

These may become later specifications.

---

## 8. Core concepts

### 8.1 Dataset specification

A YAML document defining:

* Dataset identity
* Source location
* File format
* Sheet selection
* Data contract
* Validation rules
* Change thresholds
* Reporting configuration

### 8.2 Snapshot

An immutable copy of source bytes that were retrieved successfully.

Each snapshot contains:

* Snapshot ID
* Dataset ID
* Retrieval timestamp
* Source type and original location
* Sanitized HTTP metadata when applicable
* File checksum
* File size
* Stored file path

A snapshot does not contain validation results, parsed schema or row count.
Those values belong to a validation run. A file that was retrieved successfully
but cannot be parsed remains a valid snapshot so that the failure can be
reproduced.

### 8.3 Validation run

One execution of the DataPulse pipeline against one specification and, when
retrieval succeeds, one snapshot.

Each run has a collision-resistant run ID and records:

* Dataset ID
* Canonical specification checksum
* DataPulse version
* Start and completion timestamps
* Snapshot ID and checksum when available
* Parser and schema profile when available
* Reference-data versions and checksums
* Selected baseline when available
* Findings, summary and exit code

A run can exist without a snapshot when specification or source retrieval
fails. A run can exist without a table profile when parsing fails.

### 8.4 Rule

A deterministic check that returns zero or more findings.

Table rules operate on a parsed table. Specification, source and parser checks
are pipeline checks rather than table rules, but they produce the same canonical
finding model.

### 8.5 Finding

A validation result with:

* Rule ID
* Rule type
* Pipeline stage
* Severity
* Stable finding code
* Message
* Evidence
* Affected column
* Affected rows
* Current value
* Expected value
* Whether the evidence sample was truncated

Findings must never contain complete source rows by default.

### 8.6 Baseline

An explicitly identified previous run used for change comparison.

The default automatic baseline policy is:

1. A run is eligible only when retrieval and parsing succeeded.
2. A run containing an `error` or `fatal` finding is not automatically eligible.
3. The most recent eligible completed run becomes the automatic baseline for
   the next run.
4. A run containing ordinary validation errors may become a baseline only after
   explicit acceptance through the baseline CLI.
5. The baseline is resolved and recorded before the current run is evaluated.
   The current run can never select itself.
6. A failed current run must not replace or remove the existing baseline.

Baseline state is stored as an atomic pointer to a run ID. It must not be
reconstructed from directory timestamps.

### 8.7 Table profile

The table profile is run-derived metadata that includes:

* Original and normalized column names
* Declared and inferred types
* Row count
* Null counts
* Bounded example values
* Unique-value counts when available

The table profile is not part of the immutable snapshot.

---

## 9. Example dataset specification

```yaml
spec_version: "1"

dataset:
  id: vietnam-province-population
  name: Vietnam Population by Province
  description: Population statistics grouped by administrative province
  owner: Example public agency
  tags:
    - population
    - vietnam
    - province

source:
  type: http
  url: https://example.gov.vn/data/population.xlsx
  format: xlsx
  timeout_seconds: 30
  max_size_mb: 50
  max_redirects: 5

parser:
  xlsx:
    sheet:
      name: Population
    formula_mode: cached_value
    max_uncompressed_size_mb: 200
    max_rows: 1000000
    max_columns: 1000

schema:
  allow_extra_columns: false
  column_name_matching: exact
  empty_string_is_null: true
  whitespace_only_is_null: true

  columns:
    province_code:
      type: string
      required: true
      nullable: false
      unique: true

    province_name:
      type: string
      required: true
      nullable: false

    year:
      type: integer
      required: true
      nullable: false
      min: 2000
      max: 2100

    population:
      type: integer
      required: true
      nullable: false
      min: 0

rules:
  - id: valid-province-code
    type: reference
    column: province_code
    reference: vn_administrative_units
    reference_field: code
    reference_version: bundled
    severity: error

  - id: no-duplicate-province-year
    type: unique_combination
    columns:
      - province_code
      - year
    severity: error

  - id: population-null-threshold
    type: null_percentage
    column: population
    max: 0
    severity: error

change_detection:
  baseline_policy: latest_passing

  row_count:
    maximum_decrease_percentage: 10
    maximum_increase_percentage: 30
    severity: warning

  schema:
    detect_added_columns: true
    detect_removed_columns: true
    detect_type_changes: true

reporting:
  output_directory: .datapulse/reports
  sample_limit: 20
  include_full_rows: false
  formats:
    - json
    - markdown
```

`source.type: http` covers both HTTP and HTTPS URLs. TLS verification is
enabled and cannot be disabled from an MVP dataset specification.

A local source uses this shape:

```yaml
source:
  type: local
  path: tests/fixtures/data/population.xlsx
  format: xlsx
  max_size_mb: 50
```

This replaces only the `source` block; the matching `parser.xlsx` block remains
required.

A CSV parser uses this shape:

```yaml
parser:
  csv:
    encoding: utf-8
    delimiter: ","
    header_row: 1
```

Parser blocks are discriminated by `source.format`. Supplying `parser.csv` for
an XLSX source, both parser blocks, or no matching parser block produces a
field-specific specification error.

For MVP, relative local source paths are resolved from the directory containing
the specification file. Relative state and reporting paths are resolved from
the CLI working directory. Both resolved bases are recorded so behavior is
auditable.

### 9.1 Configuration field contract

All mappings reject unknown keys. Unless marked optional or given a default,
fields are required.

#### Root fields

| Field | Type | Default or constraint |
| --- | --- | --- |
| `spec_version` | string | Must equal `"1"` |
| `dataset` | object | Required |
| `source` | discriminated object | Required |
| `parser` | discriminated object | Required |
| `schema` | object | Required |
| `rules` | list | `[]` |
| `change_detection` | object | Defaults described below |
| `reporting` | object | Defaults described below |

#### Dataset fields

| Field | Type | Default or constraint |
| --- | --- | --- |
| `id` | string | Required; must match the dataset-ID rule in FR-001 |
| `name` | non-empty string | Required |
| `description` | string or null | `null` |
| `owner` | string or null | `null` |
| `tags` | list of unique strings | `[]` |

#### Source fields

| Field | HTTP source | Local source |
| --- | --- | --- |
| `type` | Literal `http` | Literal `local` |
| `url` | Required HTTP/HTTPS URL | Forbidden |
| `path` | Forbidden | Required file path |
| `format` | `csv` or `xlsx` | `csv` or `xlsx` |
| `timeout_seconds` | Number greater than 0, default `30`, maximum `300` | Forbidden |
| `max_size_mb` | Number greater than 0, default `50`, maximum `1024` | Same |
| `max_redirects` | Integer `0..10`, default `5` | Forbidden |

All `*_mb` limits use mebibytes (`1 MiB = 1,048,576 bytes`) despite the concise
field suffix.

#### Parser fields

| Field | Type | Default or constraint |
| --- | --- | --- |
| `csv.encoding` | string | `utf-8`; must name an installed Python text codec |
| `csv.delimiter` | one-character string | `,` |
| `csv.header_row` | positive integer | `1` |
| `csv.max_rows` | positive integer | `10000000` |
| `csv.max_columns` | positive integer | `10000` |
| `xlsx.sheet.name` | non-empty string | Mutually exclusive with `index` |
| `xlsx.sheet.index` | non-negative integer | Mutually exclusive with `name` |
| `xlsx.formula_mode` | string | Literal `cached_value` |
| `xlsx.max_uncompressed_size_mb` | positive integer | `200` |
| `xlsx.max_rows` | positive integer | `1000000` |
| `xlsx.max_columns` | positive integer | `1000` |

`xlsx.sheet` may be omitted to select the first visible worksheet. The matching
parser block itself is required so parser defaults remain visible in the
canonical specification.

#### Schema and column fields

| Field | Type | Default or constraint |
| --- | --- | --- |
| `schema.allow_extra_columns` | boolean | `true` |
| `schema.column_name_matching` | string | Literal `exact` |
| `schema.empty_string_is_null` | boolean | `true` |
| `schema.whitespace_only_is_null` | boolean | `true` |
| `schema.columns` | mapping | Required; may be empty |
| `columns.<name>.type` | `string`, `integer`, `number`, `boolean`, `date` or `datetime` | Required; `unknown` is inference-only |
| `columns.<name>.required` | boolean | `true` |
| `columns.<name>.nullable` | boolean | `true` |
| `columns.<name>.unique` | boolean | `false` |
| `columns.<name>.min` / `max` | finite number or date-compatible value | Optional; `min <= max` |
| `columns.<name>.allowed_values` | non-empty list | Optional; entries must match declared type |
| `columns.<name>.regex` | string | Optional and valid only for `string` |
| `columns.<name>.date_format` | string | Optional and valid only for `date` or `datetime` |

Inline schema constraints default to severity `error`. Explicit rules require a
unique `id`, supported `type`, applicable column/columns fields and a severity
from the severity model.

#### Change-detection defaults

| Field | Default |
| --- | --- |
| `baseline_policy` | Literal `latest_passing` |
| Checksum comparison | Enabled, severity `info` |
| Added-column detection | Enabled, severity `warning` |
| Removed-column detection | Enabled; required columns use `error`, otherwise `warning` |
| Declared/inferred type-change detection | Enabled, severity `warning` |
| Row-count thresholds | Disabled until a maximum increase/decrease is configured |

Decrease thresholds are finite numbers in the inclusive range `0..100`.
Increase thresholds are finite numbers greater than or equal to `0`.

#### Reporting defaults

| Field | Default or constraint |
| --- | --- |
| `output_directory` | `.datapulse/reports` |
| `formats` | Ordered unique subset of `json`, `markdown`; default `[json, markdown]`; JSON cannot be disabled |
| `sample_limit` | `20`, integer `0..100` |
| `include_full_rows` | Must be `false` in MVP |

The canonical specification checksum is calculated from UTF-8 JSON produced
from the validated model using these rules:

1. Apply all documented defaults.
2. Sort object keys lexicographically and preserve list order.
3. Preserve Unicode values and serialize without `NaN` or infinity.
4. Normalize relative path separators to `/` without converting them to
   machine-specific absolute paths.
5. Exclude CLI overrides and runtime metadata.

The SHA-256 is calculated from the unredacted canonical bytes so source changes
remain detectable. Reports include the checksum and a separately redacted
configuration view; query values and other sensitive source values are never
included in that view.

---

## 10. Functional requirements

### FR-001 — Load specification

The system must load and validate a YAML dataset specification.

#### Acceptance criteria

* A valid specification is parsed successfully.
* An unsupported `spec_version` produces a clear error.
* Missing required fields produce a validation error.
* Unknown fields produce a validation error. MVP models are strict by default.
* Invalid severity or rule types produce a validation error.
* Error messages include the YAML field path.
* Duplicate YAML mapping keys produce a validation error.
* YAML tags that construct arbitrary language objects are not supported.
* YAML aliases and merge keys are not supported in MVP.
* Specification files larger than 1 MiB are rejected before YAML parsing.
* Dataset IDs must match `^[a-z0-9][a-z0-9-]{0,62}$`.
* Explicit rule IDs must match `^[a-z][a-z0-9-]{0,63}$` and be unique within a
  specification.
* Declared schema column names must be non-empty and unique under exact matching.
* Every column referenced by an explicit rule must be declared in
  `schema.columns`; multi-column lists must not contain duplicates.
* A specification is canonicalized and hashed with SHA-256 after validation.
* Relative local source paths are resolved from the specification directory.
  Relative state/report paths are resolved from the CLI working directory.
* Invalid cross-field combinations, such as an XLSX parser for a CSV source,
  include the relevant field paths.

Example:

```text
Invalid specification:
rules[2].severity: expected one of info, warning, error, fatal
```

---

### FR-002 — Retrieve source file

The system must retrieve a dataset from an HTTP, HTTPS or local source.

#### Acceptance criteria

* HTTP redirects are supported up to `max_redirects`, which defaults to 5.
* Redirect loops and redirects to unsupported schemes produce a fatal finding.
* Only `http` and `https` schemes are accepted for HTTP sources.
* URLs containing a username or password component are rejected.
* TLS certificate verification is enabled and cannot be disabled by YAML in MVP.
* Configured connect, read and total timeout is enforced. The single
  `timeout_seconds` value applies to each timeout category in MVP.
* Configured maximum file size is enforced for remote and local sources.
* Local sources are opened read-only and copied through the same temporary
  snapshot flow. A detectable size or modification-time change during the copy
  is fatal and the partial snapshot is discarded.
* A local source must resolve to a regular file. A symlink to a regular file is
  allowed; both configured and resolved paths are recorded, using relative
  report paths when possible.
* Remote downloads are streamed. The limit is checked against both
  `Content-Length`, when present, and actual bytes received.
* For HTTP transfer content encoding, the snapshot stores decoded entity bytes.
  The actual-byte limit applies after decoding and is authoritative;
  `Content-Length` is only an early rejection hint.
* Non-2xx final HTTP responses are reported as fatal findings.
* Partial downloads are written only to a temporary file and are never stored
  as valid snapshots.
* Temporary files are removed on a best-effort basis after failure.
* Recorded HTTP metadata is allowlisted. It includes `Content-Type`,
  `Content-Length`, `Content-Encoding`, `ETag`, `Last-Modified` and the final
  sanitized URL.
* Authentication and cookies are not supported in MVP.
* URL user information, query values, cookies, authorization headers and other
  credentials must not be copied into reports.
* HTTP proxy behavior follows HTTPX environment defaults and is recorded only
  as enabled or disabled, never with credentials.

---

### FR-003 — Store immutable snapshot

The system must store each successfully retrieved file as an immutable snapshot,
including files that later fail format validation or parsing.

Suggested path:

```text
.datapulse/
  snapshots/
    vietnam-province-population/
      2026-07-18T103000.123456Z-01J2XYZABC/
        source.xlsx
        metadata.json
```

#### Acceptance criteria

* Snapshot directories are never overwritten.
* Snapshot IDs are collision-resistant and sortable. They must not depend only
  on second-resolution timestamps.
* SHA-256 is calculated while bytes are streamed.
* The temporary file and metadata are committed atomically as far as the host
  filesystem permits.
* Metadata includes snapshot ID, dataset ID, sanitized source location,
  retrieval time in UTC, size, checksum, source type and allowlisted HTTP
  metadata.
* Identical retrievals create separate snapshot records with the same content
  checksum.
* Source filenames never control the snapshot directory path.
* Metadata files are immutable after successful commit. Run-derived information
  is stored under the run directory instead.

---

### FR-004 — Parse tabular data

The system must load CSV and XLSX files into an internal table while preserving
the raw logical value required for evidence.

General requirements:

* The configured format is validated from file structure/content, not only the
  URL or filename extension.
* A format mismatch is fatal. HTTP `Content-Type` and file extension are
  recorded as hints but are not authoritative.
* Duplicate or empty header names are fatal in MVP because column references
  would otherwise be ambiguous.
* Source row numbers are one-based physical row numbers. For a CSV with
  `header_row: 1`, the first data row has source row number 2. XLSX row numbers
  follow worksheet row numbers.
* For a quoted CSV record spanning multiple physical lines, the source row
  number is the starting physical line of that record.
* Contract-guided parsing takes precedence over automatic inference.
* A column declared as `string` preserves textual values such as `"01"`.
* Parsing or casting for validation never overwrites the raw evidence value.

#### CSV requirements

* UTF-8 is the default encoding.
* UTF-8 with BOM is supported and the BOM is not part of the first header.
* Other encodings must be configured explicitly in MVP.
* Delimiter defaults to comma and may be configured as one character.
* Automatic delimiter or encoding detection is not part of MVP.
* Quoting and escaping follow the selected CSV parser's documented RFC 4180
  compatible behavior.
* `header_row` defaults to 1.
* Configured maximum row and column counts are enforced while parsing.
* Parsing failures include line-number context where possible.

#### XLSX requirements

* Exactly one sheet is selected by a name or a zero-based index.
* If no sheet is configured, the first visible worksheet is selected and its
  resolved name/index is recorded.
* Workbooks are opened in read-only mode.
* VBA, macros, external links and embedded objects must not be executed or
  followed.
* `formula_mode` is `cached_value` in MVP. DataPulse does not evaluate formulas.
* A formula without a cached result is treated as null and produces a warning
  identifying the affected count.
* Missing configured sheets produce a fatal finding.
* Configured maximum uncompressed workbook size, row count and column count are
  enforced before or while materializing the table.

---

### FR-005 — Infer schema

The system must infer a basic schema for the current validation run.

Schema metadata includes:

* Column names
* Unicode NFC-normalized column names for profiling only
* Inferred types
* Null counts
* Example values
* Unique-value counts
* Whether example or unique counts are exact or truncated

Initial internal types:

* string
* integer
* number
* boolean
* date
* datetime
* unknown

#### Acceptance criteria

* Declared type and inferred type are stored separately.
* Type inference must be deterministic for the same bytes, parser configuration
  and DataPulse version.
* Inference rules and precedence are versioned with DataPulse and documented in
  the rule reference.
* An all-null or empty column is inferred as `unknown`.
* Mixed values that cannot be represented by one more specific supported type
  are inferred as `string`; individual type-rule failures remain reportable.
* Profiling does not change raw values.
* Profile example values use the report sample limit and stable source-row
  order.
* Unique-value counts count distinct non-null logical values; nulls are reported
  separately by `null_count`.
* Unicode NFC normalization does not trim, case-fold or alter the original
  column name and is never used for MVP column matching.

---

### FR-006 — Validate required columns

The system must detect missing and unexpected columns.

#### Acceptance criteria

* Missing required columns produce an error.
* Unexpected columns produce an error when `allow_extra_columns` is false.
* Column-order changes do not count as schema failures.
* Original column names are preserved in reports.
* Column matching is exact and case-sensitive in MVP.
* Column names are not trimmed, case-folded or otherwise normalized for
  matching. The Unicode NFC form is stored only in the profile and does not
  affect rule selection.
* Inline schema constraints receive stable generated rule IDs in the form
  `schema.column.<percent-encoded-UTF-8-column-name>.<constraint>`. Percent
  encoding uses uppercase hexadecimal bytes.

---

### FR-007 — Validate column values

The system must support declarative column-level rules.

Required rule categories:

```text
nullable
type
unique
min
max
allowed_values
regex
date_format
null_percentage
```

#### Acceptance criteria

* Each finding contains a count of affected rows.
* Reports contain a bounded sample of invalid values.
* The sample limit defaults to 20.
* Full sensitive source rows are not copied into reports by default.
* Evidence samples use ascending source-row order and are deterministic.
* A finding indicates when the sample was truncated.
* Raw evidence values are serialized using the canonical report-value rules.
* A configured rule referencing a missing column does not emit one finding per
  row. It emits one `info` rule-not-evaluated finding; the missing-column rule
  remains the primary contract error.

#### Normative rule semantics

Except for `nullable`, `type`, `date_format` and `duplicate_rows`, value rules
evaluate only non-null values that converted successfully to the declared type.
This prevents one malformed value from creating redundant downstream findings.

| Rule | MVP semantics |
| --- | --- |
| `nullable` | When `false`, null values are invalid. Empty and whitespace-only strings count as null by default. This policy is configurable only at schema level in MVP. |
| `type` | Strict contract-aware conversion. Surrounding whitespace is not trimmed. Integer accepts optional sign and decimal digits only; `1.0` is not an integer. Number uses a dot decimal separator unless a later locale-aware parser is specified. |
| `unique` | Duplicate non-null, successfully converted logical values are invalid. Type failures are excluded. Multiple nulls are handled by `nullable` and do not violate `unique`. Every row participating in a duplicate group contributes to `affected_row_count`. |
| `min` / `max` | Inclusive bounds. Values that fail type conversion are reported by `type` and are excluded from range evaluation to avoid duplicate findings. |
| `allowed_values` | Exact, case-sensitive comparison after successful conversion to the declared column type. |
| `regex` | Full-string match using the linear-time Rust `regex` syntax exposed by Polars. Backreferences and look-around are unsupported. Nulls are ignored and handled by `nullable`. Invalid syntax is a specification error. |
| `date_format` | Strict full-value parse against the configured format. MVP uses Python `strptime` directives and no locale-dependent month names. |
| `null_percentage` | `null_count / row_count * 100`. For an empty table the percentage is `0`. MVP emits no automatic empty-table finding. Boundaries are inclusive. |

Boolean parsing accepts only case-insensitive `true` and `false` in CSV text.
XLSX boolean cells retain their native boolean type. NaN and positive or
negative infinity are invalid finite numbers for `integer`, `number`, `min` and
`max` rules.

`number` accepts integer or decimal text with an optional sign and dot decimal
separator, without thousands separators. Date and datetime text defaults to
strict ISO 8601 parsing when `date_format` is absent. A date does not silently
satisfy `datetime`, or vice versa.

MVP `integer` is a signed 64-bit value. MVP `number` is a finite IEEE 754
binary64 value. Overflow, a non-zero textual value underflowing to zero, NaN
and infinity produce type findings rather than silent clamping.

When `date_format` is configured, it is the conversion format for the declared
date/datetime type. A parse failure is attributed to `date_format` rather than
also emitting a duplicate `type` finding.

Percentage-rule thresholds use exact integer ratios. A value equal to a
configured maximum passes; report display uses six decimal places with
half-even rounding.

CSV fields are source text, so a declared `string` column accepts their exact
decoded text. An XLSX numeric, boolean or date cell is not silently stringified
to satisfy a declared `string` type; it produces a type finding while its native
raw value remains available as evidence.

---

### FR-008 — Validate multi-column constraints

The system must support rules involving multiple columns.

MVP rules:

```text
unique_combination
duplicate_rows
```

Example:

```yaml
- id: unique-province-year
  type: unique_combination
  columns:
    - province_code
    - year
```

#### Acceptance criteria

* The configured column order defines the comparison tuple.
* Rows containing null in any participating column are excluded from duplicate
  comparison; nullability is validated separately.
* Rows containing a type-conversion failure in a participating column are
  excluded; the type rule remains the primary finding.
* Every row participating in a duplicate tuple contributes to
  `affected_row_count`.
* Evidence contains the configured tuple and bounded source row numbers. If the
  configured columns cover the complete table, evidence omits tuple values and
  reports duplicate group counts instead of copying the complete row.
* Missing participating columns make the rule not evaluable and produce one
  finding.
* `duplicate_rows` compares preserved raw logical values across all original
  columns in original column order and must be configured explicitly. It runs
  independently of contract type conversion. Two empty rows are duplicates;
  otherwise null-containing row tuples compare using null as a stable tuple
  value for this rule.
* `duplicate_rows` evidence contains bounded source row numbers and duplicate
  group counts, never the complete row.

---

### FR-009 — Validate reference values

The system must validate values against a packaged reference dataset.

Initial reference package:

```text
vn_administrative_units
```

The reference package must include:

* Code
* Official name
* Administrative level
* Parent code
* Effective date when available
* Source metadata
* Reference dataset version
* SHA-256 checksum
* License or usage-rights metadata

#### Acceptance criteria

* The version and checksum of the reference dataset are recorded in reports.
* Unknown codes produce findings.
* The MVP reference package is bundled with a DataPulse release. A future
  independently updateable package must use the same version and checksum
  contract.
* `reference_version: bundled` resolves to the version included with the current
  DataPulse installation. An explicit unavailable version is a fatal
  configuration/runtime finding.
* Matching must be exact by default.
* Fuzzy matching is not allowed in MVP validation results.
* Reference codes are stored and compared as strings so leading zeroes are
  preserved.
* A reference rule targeting a code field requires the source column to be
  declared as `string`; otherwise specification validation fails.
* Null values are ignored by the reference rule and handled by `nullable`.
* When effective dates exist, MVP validates membership in the selected
  reference version. Temporal `as_of` matching is post-MVP unless an explicit
  `as_of` field is added in a later specification version.

---

### FR-010 — Compare with baseline

The system must compare the current run with the baseline resolved according to
Section 8.6.

Comparison must detect:

* File checksum change
* Row-count change
* Added columns
* Removed columns
* Inferred type changes

#### Acceptance criteria

* First run sets comparison status `no_baseline` and emits one `info` finding
  with code `comparison.no_baseline`.
* Baseline resolution occurs before evaluating the current run and the selected
  baseline run ID is recorded.
* When previous row count is greater than zero, percentage change is:
  `(current - previous) / previous * 100`.
* Row-count comparison records previous count, current count, signed absolute
  change, signed percentage change and direction.
* When both previous and current row counts are zero, percentage change is `0`.
* When previous row count is zero and current row count is greater than zero,
  percentage change is `null`, direction is `increase_from_zero`, and absolute
  change is reported. Percentage thresholds are not evaluated.
* A row-count finding is emitted only when the magnitude is strictly greater
  than the configured maximum. A change exactly equal to the maximum passes.
* Threshold evaluation uses the exact integer ratio before display rounding.
  Reported percentages are rounded to six decimal places using half-even
  rounding.
* Comparison failures do not prevent normal validation.
* Baseline metadata is included in the report.
* A comparison subsystem failure produces an `error` finding by default but
  does not suppress non-comparison findings.
* Column comparison uses exact original names. Column order changes are
  recorded as metadata only and do not produce findings.
* A rename is represented as one removed and one added column in MVP.
* Declared type and inferred type changes are reported separately.
* A column changing to or from `unknown` is an inferred type change.
* Comparison output and findings use stable ordering.
* The current run becomes an automatic baseline candidate only after final
  exit-code calculation and successful canonical JSON persistence.

---

### FR-011 — Generate reports

The system must generate JSON and Markdown reports.

JSON is the canonical machine-readable format.

Markdown is intended for:

* GitHub Actions summaries
* Pull requests
* Human review
* Demo output

Required top-level JSON fields:

1. `report_schema_version`
2. `run`
3. `dataset`
4. `specification`
5. `source`
6. `snapshot`
7. `baseline`
8. `profile`
9. `comparisons`
10. `summary`
11. `findings`
12. `runtime`

#### Acceptance criteria

* `report_schema_version` is independent of dataset `spec_version`.
* JSON report schema version `1` is used for MVP.
* JSON is UTF-8, uses JSON-native booleans/nulls and does not emit non-standard
  `NaN` or infinity values.
* Dates and datetimes use ISO 8601. Runtime timestamps are UTC and use `Z`.
* `snapshot`, `profile`, `baseline` and comparison fields are nullable when the
  relevant pipeline stage did not complete.
* Findings are sorted by severity rank, stage, rule ID, column and first source
  row. Severity rank for ordering is `fatal`, `error`, `warning`, `info`.
  Stage order is the pipeline-stage order defined in Section 12; remaining text
  keys use Unicode code-point ordering.
* Samples preserve ascending source-row order.
* A best-effort JSON report is produced for specification, source and parsing
  failures whenever the output location can be resolved safely.
* If specification validation fails before a valid dataset ID or reporting
  path is known, the report is written below the default
  `.datapulse/reports/_invalid/` directory under the CLI working directory.
* Markdown is rendered from the in-memory canonical report model rather than
  independently recomputing validation results.
* User-controlled values are escaped for Markdown/HTML contexts.
* Valid-dataset reports are written as
  `<output_directory>/<dataset-id>/<run-id>.json` and `.md`. Report files use
  the collision-resistant run ID and are never overwritten.
* Complete rows are excluded unless a future specification adds an explicit
  privacy-reviewed opt-in. `include_full_rows: true` is rejected in MVP.
* `sample_limit` accepts values from 0 through 100. A value of 0 records counts
  without raw sample values.
* Runtime duration is informational and excluded from deterministic comparisons.
* Canonical JSON is authoritative for optional-output delivery warnings. An
  already-produced Markdown or GitHub summary is not required to describe a
  later failure delivering another optional output.

---

### FR-012 — Return process exit codes

Required exit codes:

```text
0  Check completed with no error or fatal findings
1  Check completed with one or more non-fatal error findings
2  Fatal specification, source, state, format, parsing or required-report failure
3  Internal DataPulse failure
```

Warnings must not cause a non-zero exit code by default.

Exit-code precedence is fixed:

```text
Internal DataPulse exception                                      → 3
Fatal specification/source/state/format/parse/required-report issue → 2
One or more non-fatal error findings                              → 1
Only warning/info findings or no findings                         → 0
```

Expected invalid input and source failures must not be reported as internal
exceptions.

The following option is included in MVP:

```bash
datapulse check dataset.yaml --fail-on warning
```

With `--fail-on warning`, a run containing warnings but no error/fatal finding
returns `1`. It does not change finding severities or baseline eligibility.

---

### FR-013 — GitHub Actions compatibility

The CLI must work in a standard GitHub Actions workflow.

Example:

```yaml
name: Monitor public datasets

on:
  schedule:
    - cron: "0 1 * * *"
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - run: pip install datapulse-vn

      - run: datapulse check datasets/population.yaml

      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: datapulse-reports
          path: .datapulse/reports
```

The Markdown report must also be appended to `$GITHUB_STEP_SUMMARY` when that
environment variable contains a writable file path.

User-controlled content must be escaped before writing the summary. Failure to
write the step summary produces a warning and does not replace an otherwise
successful JSON/Markdown report.

---

### FR-014 — Manage baseline state

The system must expose explicit baseline inspection and acceptance.

Required commands:

```bash
datapulse baseline show <dataset-id>
datapulse baseline accept <dataset-id> <run-id>
```

#### Acceptance criteria

* `show` returns the selected run ID, snapshot checksum, completion time and
  acceptance mode (`automatic` or `manual`).
* `accept` rejects an unknown dataset/run, a run without a parsed table and
  persisted canonical report, a run with exit code `2` or `3`, or a run
  belonging to another dataset.
* Manual acceptance is an intentional local state mutation and is confirmed in
  CLI output.
* Baseline pointer updates are atomic.
* Baseline updates are serialized per dataset using a filesystem lock or
  equivalent compare-and-swap mechanism.
* An automatic update must not overwrite a manually accepted baseline selected
  after the current run began.
* Concurrent automatic runs must not replace a more recently completed eligible
  baseline with an older one.
* Accepting a run never modifies its snapshot or report.
* Baseline state is scoped by dataset ID.

---

### FR-015 — Check a directory

The system must validate all YAML specifications in a directory.

#### Acceptance criteria

* Files are discovered recursively by default and processed in normalized
  relative-path order using `/` separators and Unicode code-point ordering
  without locale-aware or case-folded sorting.
* Only `.yaml` and `.yml` files are considered.
* Directory symlinks are not followed, preventing recursive cycles.
* One dataset failure does not prevent the remaining specifications from
  running.
* MVP execution is sequential to keep output and baseline updates deterministic.
* The batch exit code is the highest-precedence exit code returned by any
  dataset run.
* A batch summary lists every discovered specification, run ID, result and
  report path.
* An empty directory or a directory containing no specification files returns
  exit code `2` with a clear message.

---

## 11. Severity model

Supported severity levels:

| Severity  | Meaning                                                  |
| --------- | -------------------------------------------------------- |
| `info`    | Informational change that requires no action             |
| `warning` | Potential issue that should be reviewed                  |
| `error`   | Dataset violates its configured contract                 |
| `fatal`   | A required pipeline stage cannot produce input for later stages |

Default mappings:

| Condition               | Default severity |
| ----------------------- | ---------------- |
| Checksum changed        | info             |
| New column              | warning          |
| Removed required column | error            |
| Row-count anomaly       | warning          |
| Invalid reference code  | error            |
| Source unavailable      | fatal            |
| Required state or snapshot cannot be persisted | fatal |
| File cannot be parsed   | fatal            |
| Comparison subsystem failure | error        |
| Canonical JSON report cannot be persisted | fatal |
| Markdown or GitHub summary cannot be written | warning |

Configured severities apply to data-contract and change rules only. A
specification cannot downgrade an operational fatal condition such as an
invalid specification, unavailable source, unsafe file or parse failure.

An unexpected implementation defect is not converted into a configurable
finding; it finalizes the run as an internal failure with exit code `3`. A
best-effort report may include a `fatal` finding with stage `internal`, a stable
error code and a redacted correlation ID. The exit code remains `3`.

One rule evaluation should normally aggregate all invalid rows into one
finding. Separate findings are allowed only when they represent different
columns, constraints or failure causes.

---

## 12. Finding schema

Canonical JSON representation:

```json
{
  "rule_id": "valid-province-code",
  "rule_type": "reference",
  "stage": "validation",
  "code": "reference.unknown_value",
  "severity": "error",
  "message": "Column 'province_code' contains 3 unknown administrative codes.",
  "column": "province_code",
  "affected_row_count": 3,
  "sample_truncated": true,
  "sample": [
    {
      "source_row_number": 12,
      "value": "999"
    },
    {
      "source_row_number": 48,
      "value": "HN01"
    }
  ],
  "current": {
    "unknown_value_count": 3
  },
  "expected": {
    "reference": "vn_administrative_units",
    "reference_version": "2026.07",
    "reference_sha256": "..."
  }
}
```

Required finding fields are:

```text
rule_id
rule_type
stage
code
severity
message
affected_row_count
sample_truncated
sample
current
expected
```

`column` and `columns` are nullable and mutually exclusive. `current` and
`expected` are JSON objects and may be empty but must be present. Pipeline stage
is one of:

```text
specification
source
snapshot
parse
profile
validation
comparison
reporting
internal
```

For findings not tied to table rows, `affected_row_count` is `0`, `sample` is
empty and `sample_truncated` is `false`.

For row findings, `sample_truncated` is `true` when additional affected source
rows exist beyond those represented in `sample`.

Finding codes are stable machine-readable identifiers. Message text is intended
for humans and may improve within a report-schema version.

Canonical report values follow these rules:

* Strings preserve Unicode and source-visible leading/trailing whitespace.
* Integers and finite decimal numbers use JSON number values with stable decimal
  serialization.
* Non-finite numbers are represented as strings in evidence and are invalid for
  numeric rules.
* Dates and datetimes are ISO 8601 strings. Source datetimes without timezone
  information remain timezone-naive; DataPulse does not assume a local timezone.
* Missing/null values are JSON `null`.
* XLSX formula text is not copied into reports in MVP. Evidence identifies the
  cell and uses the cached value.

### 12.1 Canonical report field contract

| Field | Required content |
| --- | --- |
| `report_schema_version` | Literal `"1"` |
| `run` | Run ID, status, start/completion timestamps and exit code |
| `dataset` | Dataset ID, name and optional descriptive metadata when specification loading reached those fields |
| `specification` | Spec version, canonical SHA-256, source path and redacted default-expanded configuration when valid |
| `source` | Configured source, effective source after CLI override, retrieval outcome and allowlisted metadata |
| `snapshot` | Snapshot ID, SHA-256, size and stored path, or `null` |
| `baseline` | Baseline run/snapshot identifiers, acceptance mode and profile summary, or `null` |
| `profile` | Row count and ordered column profiles, or `null` |
| `comparisons` | Checksum, row-count and schema comparison objects with explicit `not_evaluated` reasons |
| `summary` | Result, counts by severity/stage and total finding count |
| `findings` | Deterministically ordered finding array |
| `runtime` | DataPulse/Python versions, platform, elapsed time, state directory and parser policy version |

Required summary result values are:

```text
PASSED                exit 0, no warnings
PASSED_WITH_WARNINGS  exit 0, one or more warnings
FAILED                exit 1
FATAL                 exit 2
INTERNAL_ERROR        exit 3
```

`--fail-on warning` changes the exit code and summary result to `FAILED` but
does not change warning severities. A comparison field that could not be
evaluated is represented explicitly; it is never silently omitted.

---

## 13. CLI specification

### Validate a specification

```bash
datapulse spec validate datasets/population.yaml
```

Success returns `0`. Invalid, missing or unsupported specifications return `2`.
This command does not retrieve a source, create a snapshot or change baseline
state.

### Check one dataset

```bash
datapulse check datasets/population.yaml
```

The command prints a concise human summary to standard output and diagnostics to
standard error. It creates a run record before retrieval and attempts to create
canonical reports for all expected failures.

### Check all specifications in a directory

```bash
datapulse check-all datasets/
```

Behavior follows FR-015.

### Use a local file instead of downloading

```bash
datapulse check datasets/population.yaml \
  --source-file tests/fixtures/population-invalid.xlsx
```

This command is important for testing and demos.

`--source-file` overrides only the source location and source type for the
current run. It preserves the configured format, parser, schema, rules, change
detection and reporting configuration. The original configured source and the
effective override path are both recorded without modifying the specification.
A relative override path is resolved from the CLI working directory because it
is a command-line argument rather than a specification field.

### Inspect or accept a baseline

```bash
datapulse baseline show vietnam-province-population
datapulse baseline accept vietnam-province-population <run-id>
```

Behavior follows FR-014.

### Compare two existing files

Post-MVP candidate:

```bash
datapulse compare old.xlsx new.xlsx \
  --spec datasets/population.yaml
```

### Display version

```bash
datapulse version
```

The command returns `0` and prints the DataPulse version, supported
`spec_version` values and canonical `report_schema_version`.

### General CLI behavior

* Commands are non-interactive by default and suitable for CI.
* Paths printed to the terminal are resolved paths, while reports store portable
  paths relative to the state or specification directory when possible.
* Expected user/data failures do not print Python tracebacks unless
  `--debug` is supplied.
* `--debug` does not change the canonical findings or exit code.
* Debug output may include stack traces but must still redact known credentials
  and sensitive URL components.
* Terminal color is disabled when output is not a TTY or `NO_COLOR` is set.
* Sorting and summary output are stable across supported platforms.

Multi-line examples use POSIX shell continuation for readability. The same
arguments are supplied on one line or with PowerShell continuation on Windows.

---

## 14. Proposed architecture

```text
CLI
 │
 └── Run Orchestrator
       ├── Specification Loader
       ├── Run Store
       ├── Source Retriever
       ├── Snapshot Store
       ├── Format Validator
       ├── Tabular Parser
       ├── Schema Profiler
       ├── Baseline Resolver
       ├── Validation Engine
       │     ├── Column Rules
       │     ├── Table Rules
       │     ├── Reference Rules
       │     └── Change Rules
       ├── Report Generator
       │     ├── JSON
       │     ├── Markdown
       │     └── GitHub Actions Summary
       └── Baseline State Store
```

The validation engine must not depend on the CLI, HTTP client or report renderer.

The orchestrator owns pipeline control flow and converts expected stage failures
into canonical findings. Source, parsing and specification checks do not
implement the table-rule protocol because they may run before a table exists.

Required pipeline order:

```text
create run
  → load and canonicalize specification
  → resolve baseline
  → retrieve source
  → commit snapshot
  → validate format and parse
  → profile
  → validate table and references
  → compare with resolved baseline
  → assemble in-memory report
  → render/write optional Markdown and GitHub summary, collecting warnings
  → calculate final summary and exit code
  → persist required canonical JSON report
  → update automatic baseline if eligible
```

An expected failure skips only stages that lack required input. Reporting and
run finalization remain best-effort.

Core rule interface:

```python
from typing import Protocol

class ValidationRule(Protocol):
    rule_id: str
    rule_type: str

    def validate(
        self,
        table: "DataTable",
        context: "ValidationContext",
    ) -> list["Finding"]:
        ...
```

`ValidationContext` contains immutable run configuration, source-row mapping,
sample limit, resolved reference datasets and optional baseline profile. It
must not expose the CLI or mutable baseline state.

---

## 15. Proposed technology stack

### Required

* Python 3.12+
* Typer for CLI
* Pydantic for specification validation
* HTTPX for file retrieval
* Polars for tabular validation
* OpenPyXL for XLSX reading
* ruamel.yaml safe loader for YAML, duplicate-key detection and source context
* Pytest for automated tests
* Ruff for linting and formatting
* Mypy or Pyright for static type checking

### Storage

MVP must use filesystem storage.

Required logical layout:

```text
.datapulse/
├── snapshots/
│   └── <dataset-id>/
│       └── <snapshot-id>/
│           ├── source.<ext>
│           └── metadata.json
├── runs/
│   └── <dataset-id>/
│       └── <run-id>/
│           └── run.json
├── reports/
│   └── <dataset-id>/
│       ├── <run-id>.json
│       └── <run-id>.md
├── baselines/
│   └── <dataset-id>.json
└── tmp/
```

State defaults to `.datapulse` relative to the CLI working directory. A
future global state-directory option may override this behavior, but the chosen
resolved path must be recorded in runtime metadata.

`reporting.output_directory` defaults to the `reports` directory shown above.
When configured to another location, `run.json` stores the resolved report
references; the canonical report has one authoritative persisted location and
is not maintained as a second mutable copy.

`run.json` also stores the immutable comparison subset required by future
baselines: snapshot checksum, row count, ordered schema/profile, parser policy,
specification checksum, reference metadata, result and completion time.
Baseline comparison must not depend on a user retaining the optional Markdown
report.

A run record transitions atomically from `running` to one terminal status:
`completed`, `fatal` or `internal_error`. Terminal run records are immutable;
only `completed` runs with exit code `0` or `1` can be baseline candidates.

Runs created before a valid dataset ID is available are stored below reserved
`_invalid` run/report directories. Valid dataset IDs cannot begin with `_`, so
they cannot collide with this namespace.

Writers must use temporary files and atomic replacement for metadata, reports
and baseline pointers. Readers must ignore incomplete temporary files.

SQLite should only be introduced when the project needs:

* Queryable historical runs
* A web dashboard
* Multiple dataset status views

Avoid introducing PostgreSQL in MVP.

### Security and privacy boundaries

Dataset specifications and downloaded files are untrusted input.

MVP guarantees:

* Safe YAML loading without arbitrary object construction, aliases or merge
  keys.
* A maximum specification file size of 1 MiB before parsing.
* No execution of macros, formulas, embedded objects or source-provided code.
* Resource limits for downloads and decompressed XLSX tables.
* No path construction from source filenames or unvalidated dataset IDs.
* Redaction of URL query values, credentials and sensitive headers in terminal
  output, logs and reports.
* Escaping of user-controlled text in Markdown and GitHub summaries.
* Bounded evidence samples and no complete rows in reports.

DataPulse is a local CLI acting with the current user's filesystem and network
authority. MVP does not provide a network sandbox and does not block private IP
ranges. CI users must review specifications before running them and apply
runner-level network restrictions when required.

Snapshots intentionally contain the complete source file. They inherit the
filesystem permissions of the state directory and must not be uploaded as CI
artifacts unless the user has reviewed the source's sensitivity. The default
example workflow uploads reports only.

### Web interface

A dashboard is not required for the first milestone.

When introduced, prefer:

* FastAPI
* Server-rendered templates
* HTMX for small interactions

Avoid building a separate SPA until the core monitoring workflow is stable.

---

## 16. Repository structure

```text
datapulse-vn/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── pyproject.toml
├── src/
│   └── datapulse/
│       ├── cli/
│       │   ├── app.py
│       │   └── commands/
│       ├── specs/
│       │   ├── models.py
│       │   └── loader.py
│       ├── sources/
│       │   ├── base.py
│       │   ├── http.py
│       │   └── local.py
│       ├── snapshots/
│       │   ├── models.py
│       │   └── store.py
│       ├── runs/
│       │   ├── models.py
│       │   ├── orchestrator.py
│       │   └── store.py
│       ├── baselines/
│       │   ├── models.py
│       │   └── store.py
│       ├── parsers/
│       │   ├── csv.py
│       │   └── xlsx.py
│       ├── profiling/
│       │   └── schema.py
│       ├── rules/
│       │   ├── base.py
│       │   ├── columns.py
│       │   ├── table.py
│       │   ├── references.py
│       │   └── changes.py
│       ├── references/
│       │   └── vn_administrative_units/
│       ├── reports/
│       │   ├── models.py
│       │   ├── json.py
│       │   └── markdown.py
│       ├── security/
│       │   ├── redaction.py
│       │   └── limits.py
│       └── errors.py
├── datasets/
│   └── examples/
├── docs/
│   ├── architecture.md
│   ├── rule-reference.md
│   ├── specification-reference.md
│   ├── adr/
│   └── specs/
│       └── 001-core-monitor/
│           ├── spec.md
│           ├── plan.md
│           └── tasks.md
└── tests/
    ├── unit/
    ├── integration/
    ├── contract/
    └── fixtures/
```

---

## 17. Spec-driven development workflow

Each meaningful feature must begin with a specification directory.

Example:

```text
docs/specs/002-reference-rules/
├── spec.md
├── plan.md
├── tasks.md
└── acceptance/
```

### `spec.md`

Describes:

* User problem
* Scope
* Functional requirements
* Non-goals
* Acceptance criteria
* Edge cases

### `plan.md`

Describes:

* Architecture decisions
* Files and modules to change
* Data model
* Dependencies
* Test strategy
* Migration concerns

### `tasks.md`

Contains small, ordered implementation tasks.

Example:

```markdown
- [ ] T001 Define SourceSpec Pydantic model
- [ ] T002 Add YAML specification loader
- [ ] T003 Add invalid-specification fixtures
- [ ] T004 Implement HTTP source retriever
- [ ] T005 Enforce download size limit
- [ ] T006 Implement SHA-256 snapshot storage
- [ ] T007 Add end-to-end CLI integration test
```

### Implementation rule

Code must not be merged unless:

* The relevant spec is approved.
* Acceptance criteria are represented by tests.
* User-facing configuration changes are documented.
* Backward compatibility has been considered.
* Canonical specification and report schemas have version-impact analysis.
* Security and privacy acceptance criteria are represented by tests.

---

## 18. Architecture Decision Records

Initial ADRs must include:

### ADR-001 — Python as the implementation language

Reason:

* Strong ecosystem for tabular data.
* Easy contributor onboarding.
* Suitable for CLI, validation and future API development.

### ADR-002 — YAML as the dataset contract format

Reason:

* Human-readable.
* Works well in Git repositories.
* Suitable for non-programmers.
* Easy to review in pull requests.

### ADR-003 — Filesystem-based state for MVP

Reason:

* Zero infrastructure.
* Easy local and CI execution.
* Snapshots can be inspected manually.

### ADR-004 — JSON as canonical report format

Reason:

* Stable machine-readable contract.
* Markdown and future UI can be generated from JSON.

### ADR-005 — No arbitrary code in configuration

Reason:

* Security.
* Reproducibility.
* Easier specification validation.

### ADR-006 — Preserve raw values separately from typed values

Reason:

* Identifiers with leading zeroes must remain exact.
* Findings need faithful source evidence.
* Type validation must not mutate snapshots.

### ADR-007 — Baselines reference completed runs

Reason:

* Comparison requires profile and validation state, not only source bytes.
* Manual acceptance must be auditable.
* Failed current runs must not poison future comparisons.

### ADR-008 — Version specification and report contracts independently

Reason:

* Dataset configuration compatibility and report-consumer compatibility evolve
  at different rates.
* Canonical machine-readable output requires an explicit migration boundary.

---

## 19. Testing strategy

### Unit tests

Cover:

* Specification parsing
* Individual validation rules
* Severity mapping
* Schema inference
* Exit-code calculation
* Report serialization
* Baseline eligibility and precedence
* Canonical value serialization
* Redaction and Markdown escaping

### Integration tests

Cover:

* HTTP download to snapshot
* CSV parsing and validation
* XLSX parsing and validation
* Baseline comparison
* JSON and Markdown report generation
* Atomic run, snapshot and baseline state writes
* Best-effort fatal report generation
* `check-all` aggregation

### Contract tests

Every built-in rule must have fixtures for:

* Passing dataset
* Failing dataset
* Empty dataset
* Missing column
* Null values
* Incorrect type
* Empty and whitespace-only strings
* Duplicate values and duplicate tuples
* Leading-zero identifiers
* Stable evidence sampling above and below the sample limit

### Required edge-case tests

The automated suite must include:

* UTF-8 CSV with and without BOM
* Invalid UTF-8 when no matching encoding is configured
* Header-only and completely empty files
* Duplicate and empty column names
* Mixed-type and all-null columns
* A declared string code `"01"` remaining distinct from `"1"`
* Previous row count `0` with current row count `0` and greater than `0`
* Two runs started within the same second
* XLSX missing sheet, formula without cached value and configured cell limits
* Download exceeding the limit with and without `Content-Length`
* Redirect loop and redirect to an unsupported scheme
* Response metadata containing credentials or sensitive query values
* Markdown/HTML control content in source values
* Duplicate YAML keys and unknown YAML fields
* Specification-relative local paths and working-directory-relative report paths
* A validation-error run not replacing an existing passing baseline
* Manual acceptance of an eligible error run
* Reference version or checksum changing while source bytes remain unchanged

### End-to-end test

Required scenario:

```bash
datapulse check tests/fixtures/specs/population.yaml \
  --source-file tests/fixtures/data/population-valid.xlsx

datapulse check tests/fixtures/specs/population.yaml \
  --source-file tests/fixtures/data/population-invalid.xlsx
```

Assertions:

* The first exit code is `0` and establishes an automatic baseline.
* The second exit code is `1`.
* Separate JSON and Markdown reports are created for both runs.
* Invalid province codes are reported.
* Duplicate province-year pairs are reported.
* Row-count comparison is deterministic.
* The baseline run ID and snapshot checksum are present in the second report.
* The invalid second run does not replace the passing baseline.
* Repeating the scenario in a fresh state directory produces the same
  deterministic report payload excluding documented runtime metadata.

### Network tests

Most automated tests must not depend on external websites.

Use:

* Local fixture files
* Mock HTTP server
* Recorded HTTP metadata where appropriate

Only optional scheduled tests may use real public URLs.

Tests must run with isolated temporary state directories and must not read or
modify a developer's `.datapulse` state.

### Platform and resource tests

The supported test matrix covers Linux, macOS and Windows on Python 3.12. At
least Linux also tests the newest supported Python version.

Fixtures for size limits should be generated compactly or streamed by a mock
server; the repository must not contain unnecessarily large binary fixtures.

---

## 20. Demo specification

The demo should take between three and five minutes.

### Demo dataset

Use a small fictional dataset based on provincial population data.

Version 1:

```csv
province_code,province_name,year,population
01,Hà Nội,2025,8500000
79,Thành phố Hồ Chí Minh,2025,9500000
48,Đà Nẵng,2025,1300000
```

Version 2 introduces:

* Missing `province_name` column
* Invalid administrative code `999`
* Duplicate province-year record
* Negative population
* Significant row-count reduction

### Demo flow

1. Show the YAML data contract.
2. Run DataPulse against version 1.
3. Show a passing report.
4. Run DataPulse against version 2.
5. Show detected schema and data-quality failures.
6. Open the Markdown report.
7. Show the GitHub Actions workflow failing.
8. Fix one issue and rerun the check.

### Main demo message

DataPulse detects when public data changes in ways that could silently break applications or invalidate analysis.

---

## 21. Milestones

### Milestone 0 — Repository foundation

Deliverables:

* Repository structure
* License
* Contribution guide
* CI workflow
* Formatting and type-checking
* Specification process
* Initial ADRs

Exit condition:

```text
A contributor can clone the repository, install dependencies and run tests.
```

### Milestone 1 — Local CSV validator

Deliverables:

* YAML specification loader
* Local file source
* CSV parser
* Schema profiler
* Required and unexpected-column rules
* All MVP column rules
* `unique_combination` and `duplicate_rows`
* Versioned canonical JSON report
* CLI exit codes
* Run store and raw-value preservation

Exit condition:

```text
A local CSV file can be validated through one CLI command.
```

### Milestone 2 — HTTP snapshots

Deliverables:

* HTTP downloader
* Timeout and size limits
* SHA-256 checksum
* Immutable snapshot storage
* Source metadata
* XLSX parser and resource limits
* Fatal best-effort reports

Exit condition:

```text
A remote CSV or XLSX file can be downloaded and stored reproducibly.
```

### Milestone 3 — Change detection

Deliverables:

* Baseline resolver
* Automatic baseline eligibility
* Baseline show/accept commands
* Schema comparison
* Row-count comparison
* Checksum comparison
* Markdown report

Exit condition:

```text
DataPulse can explain meaningful differences between two runs.
```

### Milestone 4 — Vietnamese reference validation

Deliverables:

* Administrative-unit reference package
* Exact-code validation
* Versioned reference metadata
* Reference checksum and provenance
* Reference-rule documentation

Exit condition:

```text
DataPulse can identify invalid administrative codes in a dataset.
```

### Milestone 5 — GitHub Actions demo release

Deliverables:

* Scheduled example workflow
* GitHub Step Summary output
* Deterministic `check-all`
* Example dataset specifications
* Demo script
* `v0.1.0` release

Exit condition:

```text
A user can fork the repository, edit a YAML file and begin monitoring a dataset.
```

---

## 22. Suggested first GitHub issues

### Issue 1 — Define specification models

Implement Pydantic models for:

* Dataset
* Source
* Schema
* Column
* Rule
* Change detection
* Reporting

### Issue 2 — Implement `datapulse spec validate`

Validate YAML and print field-specific errors.

### Issue 3 — Implement local-file source

Allow fixtures and local datasets to be monitored.

### Issue 4 — Implement CSV parser

Support configurable delimiter, encoding and header row.

### Issue 5 — Implement required-column rule

Detect missing and unexpected columns.

### Issue 6 — Implement column type rule

Validate string, integer, number, boolean, date and datetime values.

### Issue 7 — Implement deterministic schema profiler

Profile declared/inferred types, nulls, unique counts and bounded examples
without mutating raw evidence.

### Issue 8 — Implement remaining column and table rules

Implement nullability, uniqueness, ranges, allowed values, regex, date format,
null percentage, unique combinations and duplicate rows with canonical evidence
sampling.

### Issue 9 — Define run, snapshot and baseline models

Create distinct Pydantic models and filesystem contracts for immutable snapshots,
validation runs and atomic baseline pointers.

### Issue 10 — Define canonical report model

Create Pydantic models for validation output.

### Issue 11 — Implement JSON report renderer

Serialize reports using a stable schema.

### Issue 12 — Implement CLI exit-code policy

Calculate exit code from the highest finding severity.

### Issue 13 — Implement baseline lifecycle

Resolve the baseline before a run and add automatic eligibility plus explicit
show/accept commands.

### Issue 14 — Implement safe HTTP snapshot retrieval

Stream downloads, enforce redirects/timeouts/size limits, redact metadata and
commit snapshots atomically.

### Issue 15 — Implement XLSX parser

Read cached values without evaluating formulas and enforce workbook resource
limits.

### Issue 16 — Add complete population demo fixture

Create valid and invalid example datasets and an end-to-end test.

### Issue 17 — Implement deterministic `check-all`

Discover specifications in stable order, continue after per-dataset failures
and aggregate exit codes.

### Issue 18 — Package Vietnamese administrative references

Add versioned data, checksum, provenance, license metadata and exact string-code
validation.

### Issue 19 — Implement Markdown and GitHub summaries

Render escaped Markdown from the canonical report model and append it safely to
GitHub Step Summary.

### Issue 20 — Add security and failure-path contracts

Test size/redirect limits, YAML restrictions, metadata redaction, formula
safety, atomic writes and best-effort fatal reports.

---

## 23. Resolved MVP decisions

The following decisions are normative for specification version `1`:

1. Column matching is exact and case-sensitive.
2. Column names and values are not trimmed or normalized automatically.
3. Empty and whitespace-only strings count as null by default.
4. Raw source values are preserved separately from converted logical values.
5. A run with `error` or `fatal` findings does not become an automatic baseline.
6. A parsed run with ordinary validation errors may be accepted manually.
7. Finding samples default to 20 and use stable source-row order.
8. Reports never contain complete rows in MVP.
9. CSV encoding and delimiter are explicit; automatic detection is post-MVP.
10. XLSX formulas use cached values and are never evaluated.
11. Warnings appear in the default CLI and Markdown summary but do not fail a
    run unless `--fail-on warning` is used.
12. Administrative reference data is bundled, versioned, checksummed and
    recorded in every run that uses it.
13. Reference code matching is exact and string-based.
14. JSON report schema and YAML specification schema are versioned separately.
15. Determinism applies to validation payload, not timestamps, durations or
    generated paths.
16. Source, parser and specification failures produce canonical findings even
    though they are not table rules.
17. Local source paths are specification-relative; state and report paths are
    CLI-working-directory-relative.
18. Batch checks run sequentially in MVP.

Potential changes to these decisions require either a backward-compatible new
field or a new `spec_version`. They must not be introduced as silent behavior
changes.

---

## 24. Success metrics

### Technical metrics

* A new user can configure their first dataset in under 15 minutes.
* A normal check starts through one CLI command.
* Core tests have at least 85% branch coverage.
* The CLI works on Linux, macOS and Windows.
* Validation payload is deterministic under the inputs defined in Section 4.8.
* Dataset specifications remain backward-compatible within major versions.
* Report consumers remain compatible within a `report_schema_version`.
* Fatal-path reports and redaction/resource-limit behavior are covered by
  automated tests.

### Community metrics

* Five real dataset specifications contributed.
* Three external contributors.
* One external organization using DataPulse in CI.
* At least two country-specific reference-data proposals.
* Documentation for creating a custom rule.

### Product validation metric

The most important early metric is not GitHub stars.

The first validation target is:

```text
At least three users run DataPulse repeatedly against a real dataset.
```

---

## 25. Future specifications

Potential later specs:

* `002-http-caching`
* `003-reference-rule-plugins`
* `004-dataset-history-database`
* `005-web-dashboard`
* `006-email-and-webhook-notifications`
* `007-pdf-table-monitoring`
* `008-open-data-catalog-discovery`
* `009-community-dataset-registry`
* `010-schema-suggestion-engine`
* `011-dataset-provenance`
* `012-international-reference-packages`
* `013-temporal-reference-validation`
* `014-locale-aware-parsing`

---

## 26. Definition of MVP complete

The MVP is complete when a user can:

1. Install DataPulse.
2. Describe a CSV or XLSX dataset in YAML.
3. Download or select the dataset.
4. Validate its schema and values.
5. Compare it with an accepted baseline run.
6. Receive JSON and Markdown reports.
7. Fail a CI workflow when a data contract is violated.
8. Validate Vietnamese administrative codes.
9. Inspect and explicitly accept baseline state.
10. Check a directory of specifications deterministically.
11. Reproduce the complete workflow using documented examples.

The MVP is not complete merely because individual validation rules exist. The
full source-to-report workflow must work end to end, including expected fatal
failures, immutable snapshots, baseline lifecycle, report generation and CI exit
codes.

---

## Appendix A — MVP requirement traceability

| Requirement | Primary verification | First complete milestone |
| --- | --- | --- |
| FR-001 Specification loading | Unit and invalid-spec contract tests | Milestone 1 |
| FR-002 Source retrieval | Mock-server integration and security tests | Milestone 2 |
| FR-003 Immutable snapshots | Filesystem integration and concurrency tests | Milestone 2 |
| FR-004 CSV/XLSX parsing | Parser contract and resource-limit tests | Milestones 1–2 |
| FR-005 Schema inference | Determinism unit/contract tests | Milestone 1 |
| FR-006 Required/unexpected columns | Rule contract tests | Milestone 1 |
| FR-007 Column values | Per-rule contract tests | Milestone 1 |
| FR-008 Multi-column constraints | Per-rule contract tests | Milestone 1 |
| FR-009 Reference values | Version/checksum/reference fixtures | Milestone 4 |
| FR-010 Baseline comparison | Multi-run integration tests | Milestone 3 |
| FR-011 Reports | JSON-schema snapshots and Markdown escaping tests | Milestones 1–3 |
| FR-012 Exit codes | Unit matrix and CLI end-to-end tests | Milestone 1 |
| FR-013 GitHub Actions | Workflow fixture and summary integration test | Milestone 5 |
| FR-014 Baseline state | Atomic-state and concurrent-run tests | Milestone 3 |
| FR-015 Directory checks | Ordered batch end-to-end tests | Milestone 5 |

Every acceptance criterion in Section 10 must map to at least one named test in
`plan.md` before implementation tasks are approved.
