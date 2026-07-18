# Core Dataset Monitor — Document Map

**Feature:** `001-core-monitor`
**Status:** Ready for implementation review
**Dataset specification version:** `1`
**Report schema version:** `1`

This directory is the authoritative planning package for the DataPulse VN MVP.
It replaces the former single-file specification with small, topic-owned
documents.

The optional web interface is specified separately in
[`../002-dashboard/README.md`](../002-dashboard/README.md). The core monitor
does not depend on that feature.

## Reading order

Read only the context pack required for the current task.

### Product and scope

1. [`spec.md`](spec.md)
2. [`plan.md`](plan.md)
3. [`tasks.md`](tasks.md)
4. [`adr/README.md`](adr/README.md)

### Configuration work

1. [`requirements/01-specification-config.md`](requirements/01-specification-config.md)
2. [`contracts/dataset-spec-v1.schema.json`](contracts/dataset-spec-v1.schema.json)
3. [`acceptance/traceability.md`](acceptance/traceability.md)

### Source and snapshot work

1. [`requirements/02-source-and-snapshots.md`](requirements/02-source-and-snapshots.md)
2. [`contracts/filesystem-state-v1.md`](contracts/filesystem-state-v1.md)
3. [`requirements/07-security-and-resource-limits.md`](requirements/07-security-and-resource-limits.md)

### Parser and profiler work

1. [`requirements/03-parsing-and-profiling.md`](requirements/03-parsing-and-profiling.md)
2. [`contracts/inference-policy-v1.md`](contracts/inference-policy-v1.md)
3. [`plan.md`](plan.md#parsed-table-design)

### Validation-rule work

1. [`requirements/04-validation-rules.md`](requirements/04-validation-rules.md)
2. [`contracts/rule-semantics-v1.md`](contracts/rule-semantics-v1.md)
3. [`contracts/finding-codes.md`](contracts/finding-codes.md)

### Baseline and comparison work

1. [`requirements/05-baseline-and-change-detection.md`](requirements/05-baseline-and-change-detection.md)
2. [`contracts/filesystem-state-v1.md`](contracts/filesystem-state-v1.md)

### Reporting and CLI work

1. [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md)
2. [`contracts/report-v1.schema.json`](contracts/report-v1.schema.json)
3. [`contracts/finding-codes.md`](contracts/finding-codes.md)

### Test work

1. [`acceptance/traceability.md`](acceptance/traceability.md)
2. [`acceptance/fixtures.md`](acceptance/fixtures.md)
3. [`acceptance/end-to-end-scenarios.md`](acceptance/end-to-end-scenarios.md)

### Contract and golden-example review

1. [`contracts/dataset-spec-v1.schema.json`](contracts/dataset-spec-v1.schema.json)
2. [`examples/population.yaml`](examples/population.yaml)
3. [`contracts/report-v1.schema.json`](contracts/report-v1.schema.json)
4. [`examples/report-passed.json`](examples/report-passed.json)
5. [`examples/report-failed.json`](examples/report-failed.json)
6. [`examples/report-fatal.json`](examples/report-fatal.json)
7. [`examples/report-internal.json`](examples/report-internal.json)

## Source-of-truth ownership

| Topic | Authoritative document |
| --- | --- |
| Product goal, MVP boundary and non-goals | [`spec.md`](spec.md) |
| YAML field contract | [`contracts/dataset-spec-v1.schema.json`](contracts/dataset-spec-v1.schema.json) |
| Human explanation of YAML | [`requirements/01-specification-config.md`](requirements/01-specification-config.md) |
| Source and snapshot behavior | [`requirements/02-source-and-snapshots.md`](requirements/02-source-and-snapshots.md) |
| Parsing behavior | [`requirements/03-parsing-and-profiling.md`](requirements/03-parsing-and-profiling.md) |
| Inference precedence | [`contracts/inference-policy-v1.md`](contracts/inference-policy-v1.md) |
| Rule behavior | [`contracts/rule-semantics-v1.md`](contracts/rule-semantics-v1.md) |
| Baseline and comparison behavior | [`requirements/05-baseline-and-change-detection.md`](requirements/05-baseline-and-change-detection.md) |
| Canonical finding codes | [`contracts/finding-codes.md`](contracts/finding-codes.md) |
| JSON report structure | [`contracts/report-v1.schema.json`](contracts/report-v1.schema.json) |
| CLI and renderer behavior | [`requirements/06-reporting-and-cli.md`](requirements/06-reporting-and-cli.md) |
| State paths and atomicity | [`contracts/filesystem-state-v1.md`](contracts/filesystem-state-v1.md) |
| Security and resource limits | [`requirements/07-security-and-resource-limits.md`](requirements/07-security-and-resource-limits.md) |
| Module design and implementation choices | [`plan.md`](plan.md) |
| Architecture decision rationale | [`adr/README.md`](adr/README.md) |
| Ordered implementation work | [`tasks.md`](tasks.md) |
| Requirement-to-test mapping | [`acceptance/traceability.md`](acceptance/traceability.md) |
| Contract-conformant examples and golden outputs | [`examples/`](examples/) |

If two documents disagree, the document named in this table wins. The conflict
must still be corrected before merge.

## Requirement identifiers

Functional requirements retain the stable IDs `FR-001` through `FR-015`.
Acceptance criteria use the form `FR-001-AC-01`. Test names in the traceability
matrix are normative verification targets.

Finding codes are separate from requirement IDs. They are stable API values and
must be changed only through report-schema compatibility review.

## Change workflow

1. Update the topic-owning requirement or contract.
2. Update `acceptance/traceability.md`.
3. Update examples or golden reports when observable output changes.
4. Record architecture-impacting changes in `plan.md` and the relevant ADR.
5. Update `tasks.md` only after the requirement and plan are approved.
6. Run document checks and contract/example validation.

Do not copy normative rules into multiple files. Link to the source of truth.

## Context-size policy

To reduce missed context:

* A requirement document should remain below roughly 800 lines.
* A task should name its required context pack.
* Agents implementing one domain should not need the archived monolith.
* Cross-domain changes must explicitly list every affected source-of-truth file.
* Machine contracts and golden examples are loaded only for tasks that use them.

## Historical document

The pre-split specification is preserved at
[`archive/spec-v0.2-monolith.md`](archive/spec-v0.2-monolith.md). It is
non-normative and must not be edited to reflect new decisions.
