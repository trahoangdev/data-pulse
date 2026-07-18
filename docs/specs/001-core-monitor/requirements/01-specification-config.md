# Specification Configuration Requirements

**Owns:** FR-001 and human-facing YAML behavior
**Machine contract:** [`../contracts/dataset-spec-v1.schema.json`](../contracts/dataset-spec-v1.schema.json)

## FR-001 — Load specification

DataPulse must load, validate, default-expand and canonicalize a YAML dataset
specification before retrieving a source.

## Root model

```yaml
spec_version: "1"
dataset: {}
source: {}
parser: {}
schema: {}
rules: []
change_detection: {}
reporting: {}
```

Unknown keys are rejected at every level. `dataset`, `source`, `parser` and
`schema` are required. Other root fields receive contract-defined defaults.

## Dataset identity

* `dataset.id` matches `^[a-z0-9][a-z0-9-]{0,62}$`.
* `dataset.name` is non-empty.
* IDs beginning with `_` are impossible and reserved for internal state.
* Tags are unique exact strings.

## Source/parser discrimination

* Source type is exactly `http` or `local`.
* Format is exactly `csv` or `xlsx`.
* HTTP sources require `url`; local sources require `path`.
* Exactly one parser block matching `source.format` is required.
* `source.type: http` covers both HTTP and HTTPS URLs.
* TLS verification cannot be disabled in YAML.

## Schema and rules

* Declared column names are non-empty.
* Declared types are `string`, `integer`, `number`, `boolean`, `date` or
  `datetime`.
* `unknown` is inference-only.
* Explicit rule IDs match `^[a-z][a-z0-9-]{0,63}$` and are unique.
* Every explicit rule column is declared in `schema.columns`.
* Multi-column lists contain no duplicates.
* Rule-specific field combinations are validated by the machine schema and
  Pydantic cross-field validators.

## Path resolution

* Relative local paths in YAML are resolved from the specification directory.
* Relative state and report paths are resolved from the CLI working directory.
* A relative `--source-file` override is resolved from the CLI working
  directory.
* Canonical specification data preserves portable relative paths with `/`
  separators; resolved absolute paths are runtime metadata.

## Canonicalization

After validation, DataPulse produces canonical UTF-8 JSON:

1. Apply documented defaults.
2. Sort object keys lexicographically.
3. Preserve list order.
4. Preserve Unicode values.
5. Reject non-finite numbers.
6. Normalize relative path separators to `/`.
7. Exclude CLI overrides and runtime metadata.

SHA-256 is calculated from unredacted canonical bytes. Reports include the
checksum and a redacted configuration view. URL query values and credentials
never appear in that view.

## YAML safety

* Maximum specification size is 1 MiB.
* Duplicate mapping keys are rejected.
* Arbitrary object tags are rejected.
* Aliases and merge keys are rejected.
* Invalid input never invokes a constructor outside safe scalar/container types.

## Validation errors

Errors include a stable finding code, YAML field path and human message:

```text
rules[2].severity: expected one of info, warning, error, fatal
```

`datapulse spec validate` returns `0` for valid specifications and `2` for
invalid, missing or unsupported specifications. It does not retrieve, create a
snapshot or modify baseline state.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-001-AC-01 | A valid version-1 specification parses and defaults successfully. |
| FR-001-AC-02 | Unsupported `spec_version` returns a field-specific error. |
| FR-001-AC-03 | Missing required fields are rejected. |
| FR-001-AC-04 | Unknown fields at any nesting level are rejected. |
| FR-001-AC-05 | Duplicate YAML keys, aliases, merge keys and unsafe tags are rejected. |
| FR-001-AC-06 | Specifications larger than 1 MiB are rejected before YAML parsing. |
| FR-001-AC-07 | Dataset and rule ID constraints are enforced. |
| FR-001-AC-08 | Rule IDs and tags are unique; multi-column fields contain no duplicates. |
| FR-001-AC-09 | Rule columns must be declared in `schema.columns`. |
| FR-001-AC-10 | Parser/source/format mismatches identify every relevant field path. |
| FR-001-AC-11 | Relative paths resolve using the documented two-base policy. |
| FR-001-AC-12 | Canonical JSON and SHA-256 are stable across supported platforms. |
| FR-001-AC-13 | The report configuration view redacts sensitive URL components. |
| FR-001-AC-14 | `spec validate` has no snapshot or baseline side effect. |

Named tests are defined in
[`../acceptance/traceability.md`](../acceptance/traceability.md).
