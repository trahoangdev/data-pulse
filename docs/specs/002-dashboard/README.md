# Local Dashboard — Document Map

**Feature:** `002-dashboard`
**Status:** Ready for implementation review
**Dashboard API version:** `1`
**Consumes:** core report schema version `1`, filesystem state version `1`

This package specifies an optional, local-first web dashboard for DataPulse. It
does not change the behavior or release gate of `001-core-monitor`.

## Reading order

### Product and UX

1. [`spec.md`](spec.md)
2. [`requirements/01-shell-and-navigation.md`](requirements/01-shell-and-navigation.md)
3. [`requirements/02-overview-and-datasets.md`](requirements/02-overview-and-datasets.md)
4. [`requirements/03-runs-findings-and-comparisons.md`](requirements/03-runs-findings-and-comparisons.md)
5. [`requirements/04-baseline-actions.md`](requirements/04-baseline-actions.md)
6. [`requirements/05-accessibility-security-and-resilience.md`](requirements/05-accessibility-security-and-resilience.md)

### Architecture and implementation

1. [`plan.md`](plan.md)
2. [`contracts/dashboard-api-v1.md`](contracts/dashboard-api-v1.md)
3. [`adr/README.md`](adr/README.md)
4. [`tasks.md`](tasks.md)

### Verification

1. [`acceptance/traceability.md`](acceptance/traceability.md)
2. [`acceptance/end-to-end-scenarios.md`](acceptance/end-to-end-scenarios.md)
3. [`acceptance/fixtures.md`](acceptance/fixtures.md)

## Source-of-truth ownership

| Topic | Authoritative document |
| --- | --- |
| Product scope, users and release boundary | [`spec.md`](spec.md) |
| Application shell and navigation | [`requirements/01-shell-and-navigation.md`](requirements/01-shell-and-navigation.md) |
| Overview and dataset views | [`requirements/02-overview-and-datasets.md`](requirements/02-overview-and-datasets.md) |
| Run, finding, profile and comparison views | [`requirements/03-runs-findings-and-comparisons.md`](requirements/03-runs-findings-and-comparisons.md) |
| Baseline mutations | [`requirements/04-baseline-actions.md`](requirements/04-baseline-actions.md) |
| Accessibility, security and resilience | [`requirements/05-accessibility-security-and-resilience.md`](requirements/05-accessibility-security-and-resilience.md) |
| HTTP endpoint and payload behavior | [`contracts/dashboard-api-v1.md`](contracts/dashboard-api-v1.md) |
| Frontend/backend architecture and stack | [`plan.md`](plan.md) |
| Ordered implementation work | [`tasks.md`](tasks.md) |
| Requirement-to-test mapping | [`acceptance/traceability.md`](acceptance/traceability.md) |
| Canonical report shape | [`../001-core-monitor/contracts/report-v1.schema.json`](../001-core-monitor/contracts/report-v1.schema.json) |
| State layout and baseline concurrency | [`../001-core-monitor/contracts/filesystem-state-v1.md`](../001-core-monitor/contracts/filesystem-state-v1.md) |

If documents conflict, the source named in this table wins and the conflict
must be corrected before merge.

## Context-size policy

Dashboard tasks load only the relevant requirement, API section and named ADR.
They must not load the archived core monolith. Cross-feature changes must name
the affected producer contract and add compatibility tests.
