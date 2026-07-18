# DataPulse Local Dashboard Specification

**Status:** Ready for implementation review
**Document version:** 0.1
**Dashboard API version:** `1`
**Last revised:** 2026-07-18

## 1. Summary

DataPulse Local Dashboard is an optional browser interface for inspecting
datasets, runs, findings, profiles, comparisons and accepted baselines produced
by the core monitor.

It runs on the user's machine, reads the existing `.datapulse` state through a
Python API, and never replaces the canonical CLI or `report-v1` JSON contract.

```bash
pip install "datapulse[dashboard]"
datapulse serve
```

## 2. Problem

JSON and Markdown reports are reliable for automation and review, but become
hard to navigate when users monitor multiple datasets or compare many runs.
Users need a visual summary that answers:

* Which datasets currently pass, fail or have fatal runs?
* What changed since the accepted baseline?
* Which findings require attention?
* How have row counts, schema and finding counts changed?
* Which run is the accepted baseline?

## 3. Users

* Analysts reviewing monitored datasets locally.
* Dataset maintainers investigating failed checks.
* Civic-technology developers triaging changes before downstream use.
* Contributors demonstrating DataPulse without reading raw JSON.

## 4. Goals

1. Start a dashboard locally with one command.
2. Present deterministic information derived from core contracts.
3. Make critical findings and changes easy to identify and filter.
4. Support safe manual baseline acceptance.
5. Remain usable with keyboard, screen reader, zoom and narrow screens.
6. Require no Node.js runtime after the Python package is installed.
7. Preserve the core monitor's local-first and filesystem-only architecture.

## 5. Scope

### Included

* Local loopback HTTP server and browser launch.
* Dataset overview and status summary.
* Dataset run history with pagination and filters.
* Run details and canonical report inspection.
* Finding explorer.
* Schema/profile/comparison visualization.
* Baseline display and guarded manual acceptance.
* Vietnamese and English interface dictionaries.
* Light, dark and system themes.
* Responsive layouts and accessible chart alternatives.
* Read-only degraded behavior for malformed or partially available state.

### Non-goals

* Hosted SaaS, accounts, RBAC or multi-tenancy.
* Remote network binding.
* Editing dataset YAML in the browser.
* Triggering checks, scheduling jobs or uploading source files.
* Viewing or downloading raw snapshots.
* Notifications, collaboration or comments.
* Mobile-native applications.
* Database migration or server-side analytics warehouse.
* Arbitrary Markdown/HTML rendering from report values.
* Real-time WebSocket updates; manual refresh and bounded polling are enough.

## 6. Functional-requirement index

| ID | Requirement | Authoritative document |
| --- | --- | --- |
| DFR-001 | Start and stop local dashboard | [`requirements/01-shell-and-navigation.md`](requirements/01-shell-and-navigation.md) |
| DFR-002 | Navigate and preserve view state | [`requirements/01-shell-and-navigation.md`](requirements/01-shell-and-navigation.md) |
| DFR-003 | Discover and summarize datasets | [`requirements/02-overview-and-datasets.md`](requirements/02-overview-and-datasets.md) |
| DFR-004 | Inspect dataset history | [`requirements/02-overview-and-datasets.md`](requirements/02-overview-and-datasets.md) |
| DFR-005 | Inspect a run and its findings | [`requirements/03-runs-findings-and-comparisons.md`](requirements/03-runs-findings-and-comparisons.md) |
| DFR-006 | Visualize profile and comparisons | [`requirements/03-runs-findings-and-comparisons.md`](requirements/03-runs-findings-and-comparisons.md) |
| DFR-007 | Show and accept a baseline | [`requirements/04-baseline-actions.md`](requirements/04-baseline-actions.md) |
| DFR-008 | Provide an accessible responsive UI | [`requirements/05-accessibility-security-and-resilience.md`](requirements/05-accessibility-security-and-resilience.md) |
| DFR-009 | Protect local state and degrade safely | [`requirements/05-accessibility-security-and-resilience.md`](requirements/05-accessibility-security-and-resilience.md) |

## 7. Information architecture

```text
Overview
├── Datasets
│   └── Dataset detail
│       ├── Runs
│       ├── History
│       └── Baseline
└── Run detail
    ├── Summary
    ├── Findings
    ├── Schema and profile
    ├── Comparisons
    └── Raw canonical report
```

Dataset and run identifiers are shareable through query parameters in the
static dashboard shell. Filters, sorting and tabs are URL-addressable where
practical.

## 8. Primary user journeys

### Triage a failed dataset

1. Open Overview.
2. Select a failed dataset.
3. Open its latest run.
4. Filter findings to `error` and `fatal`.
5. Inspect affected columns and comparison changes.
6. Copy the run ID or report path for follow-up.

### Review a change against baseline

1. Open Dataset detail.
2. Compare latest run status and metrics with the accepted baseline.
3. Inspect row-count and schema changes.
4. Review all error/fatal findings.
5. Accept the run only through the guarded baseline flow.

## 9. Status semantics

The dashboard must preserve core meanings:

| Core result | UI label intent |
| --- | --- |
| `PASSED` | Successful run; info/warning findings may still exist |
| `FAILED` | Validation policy failed |
| `FATAL` | Expected pipeline failure prevented completion |
| `INTERNAL_ERROR` | Unexpected DataPulse defect |

Color is supplementary. Every status includes text and an icon. The UI never
recalculates canonical result or exit code.

## 10. Technology boundary

The dashboard is a consumer of:

* [`../001-core-monitor/contracts/report-v1.schema.json`](../001-core-monitor/contracts/report-v1.schema.json).
* [`../001-core-monitor/contracts/filesystem-state-v1.md`](../001-core-monitor/contracts/filesystem-state-v1.md).

The frontend must not read `.datapulse` directly. The API must use core models
and state stores rather than duplicating filesystem or baseline logic.

Exact technology choices are locked in [`plan.md`](plan.md).

## 11. Milestones

### D0 — Contracts and build foundation

API contract, frontend workspace, static export and packaged-asset checks.

### D1 — Local server and application shell

`datapulse serve`, same-origin API, navigation, theme and language shell.

### D2 — Overview and datasets

Dataset discovery, summary cards, filters, run history and empty/error states.

### D3 — Runs, findings and comparisons

Run details, finding explorer, profile tables, schema diff and accessible charts.

### D4 — Baseline actions and UX hardening

Optimistic baseline acceptance, keyboard/accessibility, responsive behavior and
security hardening.

### D5 — Packaging and release

Cross-platform wheel verification, E2E scenarios, documentation and optional
dashboard release gate.

## 12. Definition of dashboard MVP complete

The feature is complete only when a user can:

1. Install the dashboard extra and start it with one command.
2. Inspect every valid core golden report without semantic reinterpretation.
3. Navigate datasets and bounded run history.
4. Filter and inspect findings.
5. understand profile and baseline changes without relying on color alone.
6. Safely accept an eligible baseline with concurrency protection.
7. Use primary workflows with keyboard and at 200% zoom.
8. Run the packaged wheel without Node.js installed.
9. Complete every named acceptance and end-to-end test.
