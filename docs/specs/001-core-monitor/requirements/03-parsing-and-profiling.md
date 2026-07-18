# Parsing and Profiling Requirements

**Owns:** FR-004 and FR-005
**Inference contract:** [`../contracts/inference-policy-v1.md`](../contracts/inference-policy-v1.md)

## FR-004 — Parse tabular data

DataPulse validates configured format from content, then parses exactly one
logical table while preserving evidence and source-row mapping.

## Common parser behavior

* Filename extension and HTTP `Content-Type` are hints only.
* A format mismatch is fatal.
* Duplicate or empty header names are fatal.
* Contract-guided conversion takes precedence over inference.
* Raw evidence is never replaced by a converted value.
* A declared string preserves textual identifiers such as `"01"`.
* Source rows are one-based physical rows.
* For a multiline quoted CSV record, source row is its starting physical line.
* XLSX source rows are worksheet row numbers.

## Parsed table output

The parser produces the `ParsedTable` contract defined in
[`../plan.md`](../plan.md#parsed-table-design):

* Original ordered column names.
* Per-column raw values and source kinds.
* Per-row source row numbers.
* Null masks.
* Typed values.
* Conversion-error masks/codes.
* Parser warnings.

## CSV

* Default encoding is UTF-8.
* UTF-8 BOM is supported and removed before the first header.
* Other encodings are explicit Python codec names.
* Automatic encoding and delimiter detection are not MVP features.
* Delimiter defaults to comma and is exactly one character.
* `header_row` defaults to 1.
* Parsing follows Python `csv` RFC-4180-compatible quoting behavior.
* Maximum rows default to 10,000,000.
* Maximum columns default to 10,000.
* Parsing errors include starting physical line when available.

The MVP parser uses Python's standard `csv` reader to retain record-boundary
line numbers, then constructs Polars vectors for validation.

## XLSX

* Exactly one sheet is selected by non-empty name or zero-based index.
* Without a selector, the first visible worksheet is used.
* Resolved sheet name and index are recorded.
* Workbooks are opened read-only.
* Macros, embedded objects and external links are never executed or followed.
* Formula mode is exactly `cached_value`.
* Formula expressions are not copied into reports.
* A formula without a cached result produces null plus a warning.
* Missing configured sheet is fatal.
* Maximum uncompressed size defaults to 200 MiB.
* Maximum rows default to 1,000,000.
* Maximum columns default to 1,000.
* Limits are enforced before or during table materialization.

## FR-005 — Build table profile

Profile metadata includes:

* Original name and Unicode NFC form.
* Declared type and inferred type separately.
* Row count.
* Null count.
* Distinct non-null logical-value count.
* Bounded example values in source-row order.
* Whether counts/examples are exact or truncated.

Column matching always uses the exact original name. NFC form is display/profile
metadata only.

## Determinism

* Inference processes the complete bounded column, not a platform-dependent
  sample.
* Precedence and conversion grammar are versioned in the inference contract.
* An all-null/empty column is `unknown`.
* A mixed column with no single more-specific type is `string`.
* Example values use stable source order and `sample_limit`.
* Profiling never changes raw evidence.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-004-AC-01 | Configured CSV and XLSX content parses successfully. |
| FR-004-AC-02 | Extension or content-type disagreement does not override content validation. |
| FR-004-AC-03 | Actual format mismatch is fatal. |
| FR-004-AC-04 | Duplicate and empty headers are fatal. |
| FR-004-AC-05 | UTF-8 and UTF-8 BOM CSVs produce identical headers/values. |
| FR-004-AC-06 | Invalid configured encoding reports source-line context where possible. |
| FR-004-AC-07 | Delimiter and header-row configuration are enforced. |
| FR-004-AC-08 | Multiline CSV records retain starting physical line numbers. |
| FR-004-AC-09 | `"01"` remains distinct from `"1"` in a declared string column. |
| FR-004-AC-10 | XLSX sheet name/index/default selection is deterministic. |
| FR-004-AC-11 | Missing XLSX sheet is fatal. |
| FR-004-AC-12 | Formula cached values are read without evaluating formulas. |
| FR-004-AC-13 | Missing cached formula value produces null plus one aggregated warning. |
| FR-004-AC-14 | CSV/XLSX row, column and decompressed-size limits are enforced. |
| FR-005-AC-01 | Profile contains ordered original/NFC names and separate types. |
| FR-005-AC-02 | All-null/empty columns infer `unknown`. |
| FR-005-AC-03 | Mixed non-coercible columns infer `string`. |
| FR-005-AC-04 | Null and distinct-non-null counts use documented definitions. |
| FR-005-AC-05 | Examples are bounded, stable and source ordered. |
| FR-005-AC-06 | Same inputs and version produce identical profile payloads. |
