# Fixture Catalog

Fixtures are small, fictional and safe to redistribute. Most tests must not use
external network sources.

## Layout

```text
tests/fixtures/
├── specs/
├── csv/
├── xlsx/
├── references/
├── http/
└── reports/
```

## Specification fixtures

```text
valid-local-csv.yaml
valid-local-xlsx.yaml
valid-http-csv.yaml
unsupported-version.yaml
unknown-field.yaml
duplicate-key.yaml
alias.yaml
unsafe-tag.yaml
parser-format-mismatch.yaml
duplicate-rule-id.yaml
undeclared-rule-column.yaml
invalid-regex.yaml
invalid-date-format.yaml
```

Oversized YAML is generated during tests rather than committed.

## CSV fixtures

```text
population-v1-valid.csv
population-v2-invalid.csv
utf8.csv
utf8-bom.csv
invalid-utf8.csv
multiline.csv
header-only.csv
empty.csv
duplicate-header.csv
empty-header.csv
mixed-types.csv
all-null.csv
leading-zero-codes.csv
duplicate-rows.csv
```

## XLSX fixtures

```text
population-valid.xlsx
population-invalid.xlsx
multi-sheet.xlsx
missing-sheet.xlsx
native-types.xlsx
formula-cached.xlsx
formula-cache-missing.xlsx
external-link.xlsx
macro-like-content.xlsx
row-limit.xlsx
column-limit.xlsx
```

Large/resource fixtures should be generated compactly during tests.

## Reference fixtures

Before the official M4 artifact:

```text
fictional-vn-units-v1.csv
fictional-vn-units-v1.metadata.json
```

Codes include `"01"`, `"48"` and `"79"`. Metadata clearly says fictional and
must never be shipped as official reference data.

## HTTP fixtures

Use an in-process mock server for:

* 200 direct body.
* Redirect chain/loop.
* Non-2xx status.
* Slow headers/body.
* Declared oversize.
* No `Content-Length`.
* Transfer-encoded decoded oversize.
* Sensitive query/header values.

## Golden reports

The planning examples under `examples/` are copied/adapted into test fixtures:

```text
report-passed.json
report-failed.json
report-fatal.json
report-internal.json
```

Runtime-variable fields are normalized only in test comparison helpers, never
removed from the actual report contract.

## Privacy rule

No fixture contains real personal data, credentials, private endpoints or
unlicensed government data.
