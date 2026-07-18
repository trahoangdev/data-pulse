# Rule Semantics Contract v1

This document is normative for built-in rule behavior in dataset specification
version `1`.

## Common evaluation

1. Resolve exact original column names.
2. Classify nulls using schema-level policy.
3. Convert non-null values to the declared type.
4. Emit the primary null/conversion finding.
5. Run downstream rules only on successfully converted non-null values.
6. Aggregate affected rows by rule and column/column tuple.
7. Select evidence in ascending source-row order.

`date_format` owns date conversion failure when configured, avoiding a duplicate
`type` finding.

## Null classification

Default:

```text
source null          → null
empty string         → null
whitespace-only text → null
```

Raw evidence remains unchanged. Disabling either string policy affects only that
classification.

## Declared types

### `string`

* CSV decoded text is valid exactly as supplied.
* XLSX native string is valid.
* XLSX numeric/boolean/date/datetime cells are not stringified.
* Unicode, whitespace and leading zeroes are preserved.

### `integer`

* Signed 64-bit range.
* CSV grammar: optional sign followed by decimal digits only.
* `1.0`, separators and whitespace are invalid.
* Leading-zero text may convert when the column is explicitly integer.
* XLSX native numeric values are valid only when finite, integral and in range.

### `number`

* Finite IEEE-754 binary64.
* CSV grammar: optional sign, decimal digits and optional dot fraction.
* Thousands separators, locale commas, exponent syntax and whitespace are
  invalid in v1.
* Overflow, infinity, NaN and non-zero underflow to zero are invalid.
* XLSX finite integer/float cells are accepted.

### `boolean`

* CSV accepts case-insensitive `true` or `false` only.
* Whitespace is not trimmed.
* XLSX native boolean cells are accepted.
* Numeric 0/1 are not booleans.

### `date`

* Without `date_format`, CSV requires strict ISO `YYYY-MM-DD`.
* With `date_format`, Python `strptime` directives are used.
* Locale-dependent month/day names are unsupported.
* XLSX native date cells are accepted.
* Datetime values do not silently satisfy date.

### `datetime`

* Without `date_format`, CSV requires strict ISO-8601 datetime.
* With `date_format`, Python `strptime` directives are used.
* A timezone-naive value remains naive.
* XLSX native datetime cells are accepted.
* Date values do not silently become midnight datetimes.

## Inline rules

### `nullable`

When `false`, every classified null is affected.

### `type`

Every non-null value failing declared conversion is affected. Raw value and
source kind appear in bounded evidence.

### `unique`

* Compare successfully converted non-null logical values.
* Multiple nulls do not violate uniqueness.
* Type failures are excluded.
* Every row in every duplicate group contributes to affected count.

### `min` and `max`

* Bounds are inclusive.
* Type-invalid/null values are excluded.
* `min <= max` is validated in the specification.
* Date/datetime bounds use their declared conversion contract.

### `allowed_values`

* Values are validated against the declared type at specification load.
* Runtime comparison is exact and case-sensitive.
* No string normalization or fuzzy matching.

### `regex`

* Valid only for declared string columns.
* Full-string match.
* Rust `regex` syntax through Polars.
* Backreferences and look-around are unavailable.
* Invalid pattern is a specification error.

### `date_format`

* Valid only for declared date/datetime.
* Full-value strict parse.
* Becomes the declared-type conversion format.
* Failure belongs to this rule rather than duplicate `type`.

### `null_percentage`

```text
null_count / row_count * 100
```

* Empty table percentage is 0.
* Threshold is a maximum; equal passes.
* Evaluation uses exact integer ratio.
* Display rounds to six decimals, half-even.
* MVP emits no automatic empty-table finding.

## Explicit rules

### `unique_combination`

* Configured column order defines tuples.
* Rows with a null or type failure in any participating column are excluded.
* Every source row in duplicate tuples is affected.
* Evidence includes tuple values unless columns cover the complete table.
* Complete-table tuples expose only group counts/source rows.

Required fields:

```yaml
- id: unique-province-year
  type: unique_combination
  columns: [province_code, year]
  severity: error
```

### `duplicate_rows`

* Compare preserved raw logical values before contract conversion.
* Use all original columns in original order.
* Null is a stable tuple value.
* Two fully empty rows are duplicates.
* Evidence includes group counts/source rows, never complete row values.

Required fields:

```yaml
- id: no-duplicate-rows
  type: duplicate_rows
  severity: error
```

### `reference`

* Target column must be declared string.
* Exact string match against `reference_field`.
* Nulls excluded.
* No fuzzy, normalization or temporal matching.
* Leading zeroes preserved.
* Resolved reference version/checksum recorded.

Required fields:

```yaml
- id: valid-province-code
  type: reference
  column: province_code
  reference: vn_administrative_units
  reference_field: code
  reference_version: bundled
  severity: error
```

## Percentage and numeric display

Thresholds are evaluated before formatting. Percentage output uses decimal
half-even rounding to six places. Binary floating-point display uses Python's
shortest round-trippable finite representation and canonical JSON encoding.

## Not-evaluated rules

If a runtime column is missing, the explicit rule emits:

```text
code: rule.not_evaluated_missing_column
severity: info
affected_row_count: 0
```

The schema missing-column finding remains the contract error.
