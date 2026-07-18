# Finding Code Registry

Finding codes are stable machine-readable report API values. Human messages may
improve without changing a code.

## Stage order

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

## Registry

| Code | Stage | Default severity | Condition |
| --- | --- | --- | --- |
| `spec.file_not_found` | specification | fatal | Specification path is missing |
| `spec.file_too_large` | specification | fatal | YAML exceeds 1 MiB |
| `spec.invalid_yaml` | specification | fatal | YAML syntax/safety failure |
| `spec.unsupported_version` | specification | fatal | Unsupported `spec_version` |
| `spec.validation_failed` | specification | fatal | Model/cross-field validation failure |
| `source.local_not_found` | source | fatal | Local source missing |
| `source.local_not_regular_file` | source | fatal | Local source is not a regular file |
| `source.local_changed_during_read` | source | fatal | Detectable local mutation while copying |
| `source.invalid_url` | source | fatal | URL/scheme/credential violation |
| `source.http_status` | source | fatal | Final response is non-2xx |
| `source.redirect_limit` | source | fatal | Redirect count/loop failure |
| `source.redirect_scheme` | source | fatal | Redirect to unsupported scheme |
| `source.timeout` | source | fatal | Configured timeout exceeded |
| `source.size_limit_exceeded` | source | fatal | Actual/declared size limit exceeded |
| `source.retrieval_failed` | source | fatal | Other expected retrieval failure |
| `snapshot.persistence_failed` | snapshot | fatal | Atomic snapshot commit failed |
| `parse.format_mismatch` | parse | fatal | Bytes do not match configured format |
| `parse.invalid_csv` | parse | fatal | CSV cannot be decoded/parsed |
| `parse.csv_limit_exceeded` | parse | fatal | CSV row/column limit exceeded |
| `parse.invalid_xlsx` | parse | fatal | Invalid/unsupported workbook |
| `parse.xlsx_limit_exceeded` | parse | fatal | XLSX size/row/column limit exceeded |
| `parse.missing_sheet` | parse | fatal | Configured worksheet absent |
| `parse.duplicate_header` | parse | fatal | Duplicate header names |
| `parse.empty_header` | parse | fatal | Empty header name |
| `parse.formula_cache_missing` | parse | warning | Formula has no cached result |
| `profile.failed` | profile | fatal | Profile cannot be produced from parsed table |
| `schema.missing_column` | validation | error | Required column missing |
| `schema.unexpected_column` | validation | error | Extra column forbidden |
| `value.null_not_allowed` | validation | error | Non-nullable column contains null |
| `value.invalid_type` | validation | error | Declared conversion failed |
| `value.duplicate` | validation | error | Unique column contains duplicates |
| `value.below_minimum` | validation | error | Converted value below inclusive minimum |
| `value.above_maximum` | validation | error | Converted value above inclusive maximum |
| `value.not_allowed` | validation | error | Value absent from allowed set |
| `value.regex_mismatch` | validation | error | Text fails full regex |
| `value.date_format_mismatch` | validation | error | Date/datetime format parse fails |
| `value.null_percentage_exceeded` | validation | error | Null percentage exceeds maximum |
| `table.duplicate_combination` | validation | error | Multi-column tuple duplicates |
| `table.duplicate_row` | validation | error | Complete raw logical row duplicates |
| `reference.unknown_value` | validation | error | Exact code missing from reference |
| `reference.unavailable` | validation | fatal | Requested reference/version unavailable |
| `rule.not_evaluated_missing_column` | validation | info | Explicit rule lacks runtime column |
| `comparison.no_baseline` | comparison | info | No accepted baseline |
| `comparison.checksum_changed` | comparison | info | Snapshot SHA-256 changed |
| `comparison.row_count_decreased` | comparison | warning | Configured decrease exceeded |
| `comparison.row_count_increased` | comparison | warning | Configured increase exceeded |
| `comparison.column_added` | comparison | warning | Exact original column added |
| `comparison.column_removed` | comparison | warning | Non-required column removed |
| `comparison.required_column_removed` | comparison | error | Required column removed |
| `comparison.declared_type_changed` | comparison | warning | Declared type changed |
| `comparison.inferred_type_changed` | comparison | warning | Inferred type changed |
| `comparison.failed` | comparison | error | Comparison subsystem expected failure |
| `reporting.markdown_failed` | reporting | warning | Markdown write failed |
| `reporting.github_summary_failed` | reporting | warning | Step Summary append failed |
| `reporting.json_failed` | reporting | fatal | Canonical JSON persistence failed |
| `internal.unexpected_exception` | internal | fatal | Unexpected defect; exit remains 3 |

## Severity overrides

Only configured validation and change rules can override their documented
severity. Specification/source/snapshot/parse/profile/reporting/internal
conditions cannot be downgraded by YAML.

## Change policy

* Adding a code is backward compatible within report schema version 1.
* Renaming/removing/reinterpreting a code requires report compatibility review.
* Rule documentation and golden reports must use only registered codes.
