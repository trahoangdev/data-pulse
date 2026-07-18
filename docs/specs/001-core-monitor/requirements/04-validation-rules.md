# Validation Rule Requirements

**Owns:** FR-006 through FR-009
**Rule contract:** [`../contracts/rule-semantics-v1.md`](../contracts/rule-semantics-v1.md)
**Finding codes:** [`../contracts/finding-codes.md`](../contracts/finding-codes.md)

The validation engine operates only on `ParsedTable`, immutable
`ValidationContext` and resolved references. It does not access the CLI, HTTP
client, report renderer or mutable baseline state.

## Common behavior

* A deterministic rule returns zero or more canonical findings.
* One rule normally aggregates all affected rows into one finding.
* Samples use ascending source-row order.
* Default sample limit is 20 and range is 0 through 100.
* `sample_truncated` identifies omitted affected rows.
* Complete rows are never included.
* Missing rule columns produce one `info` not-evaluated finding; the missing
  column remains the primary error.
* Except for null/type/date-format and raw duplicate-row checks, downstream
  rules evaluate only non-null successfully converted values.

## FR-006 — Required and unexpected columns

* Missing `required: true` columns produce `error`.
* Extra columns produce `error` when `allow_extra_columns: false`.
* Column order changes are not contract failures.
* Matching is exact and case-sensitive.
* No trim, case folding or NFC matching is performed.
* Original names appear in reports.
* Inline rule IDs use:

```text
schema.column.<percent-encoded-UTF-8-name>.<constraint>
```

Percent encoding uses uppercase hexadecimal bytes.

## FR-007 — Column-value rules

Required rules:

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

Exact conversion, null, comparison and sampling behavior is normative in the
rule contract.

## FR-008 — Multi-column constraints

Required explicit rules:

```text
unique_combination
duplicate_rows
```

`unique_combination` operates on successfully converted, non-null tuples in
configured column order. `duplicate_rows` compares preserved raw logical values
across every original column and remains independent of type conversion.

When a configured uniqueness tuple covers the complete table, evidence omits
tuple values and reports only group counts and source rows.

## FR-009 — Reference values

Initial package:

```text
vn_administrative_units
```

Required reference metadata:

* Code and official name.
* Administrative level and parent code.
* Effective date where available.
* Source/provenance.
* License or usage rights.
* Version.
* SHA-256.

Behavior:

* Matching is exact and string-based.
* Target code columns must be declared `string`.
* Leading zeroes are preserved.
* Nulls are delegated to `nullable`.
* Fuzzy matching is forbidden.
* `reference_version: bundled` resolves to the installed DataPulse package.
* An unavailable explicit version is fatal.
* Reports record reference version and checksum.
* Temporal `as_of` matching is post-MVP.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-006-AC-01 | Missing required columns produce one stable error per column. |
| FR-006-AC-02 | Unexpected columns obey `allow_extra_columns`. |
| FR-006-AC-03 | Column-order-only changes do not violate the schema. |
| FR-006-AC-04 | Exact case-sensitive names are used for matching. |
| FR-006-AC-05 | Original and NFC profile names remain distinguishable. |
| FR-006-AC-06 | Generated inline rule IDs are stable and collision-free. |
| FR-007-AC-01 | Each built-in column rule passes and fails its contract fixtures. |
| FR-007-AC-02 | Null and type failures do not create redundant downstream findings. |
| FR-007-AC-03 | Samples are bounded, stable and use source rows. |
| FR-007-AC-04 | `sample_limit: 0` returns counts without raw values. |
| FR-007-AC-05 | Non-finite/overflow/underflow numeric cases produce type findings. |
| FR-007-AC-06 | Invalid regex/date-format syntax is a specification error. |
| FR-007-AC-07 | Percentage thresholds use exact ratios and deterministic rounding. |
| FR-008-AC-01 | Duplicate combinations count every participating source row. |
| FR-008-AC-02 | Null/type-invalid tuples are excluded from `unique_combination`. |
| FR-008-AC-03 | Duplicate rows are detected even when cells fail declared type conversion. |
| FR-008-AC-04 | Complete duplicate rows never appear in evidence. |
| FR-009-AC-01 | Known bundled codes pass exact matching. |
| FR-009-AC-02 | Unknown codes produce deterministic bounded findings. |
| FR-009-AC-03 | `"01"` and `"1"` remain distinct reference values. |
| FR-009-AC-04 | Version/checksum/provenance/license metadata is present. |
| FR-009-AC-05 | Unavailable reference versions are fatal. |
| FR-009-AC-06 | Fuzzy or implicit temporal matching is never performed. |
