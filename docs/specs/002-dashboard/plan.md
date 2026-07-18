# DataPulse Local Dashboard — Implementation Plan

**Status:** Ready for implementation review
**Implements:** [`spec.md`](spec.md)
**Ordered work:** [`tasks.md`](tasks.md)

## 1. Objective

Deliver an optional local dashboard without coupling the core validation
pipeline to a web framework or requiring a Node.js runtime on user machines.

## 2. Locked technology choices

| Concern | Choice |
| --- | --- |
| Language | TypeScript, strict mode |
| UI | React |
| Web framework/build | Next.js App Router, static export only |
| Styling | Tailwind CSS |
| Component source | shadcn/ui primitives committed in-repository |
| Server-state cache | TanStack Query |
| Data tables | TanStack Table |
| Charts | Apache ECharts with SVG preferred for bounded series |
| URL state | App Router navigation/search parameters |
| API client types | Generated from a checked-in OpenAPI 3.1 snapshot |
| Python API | FastAPI with Pydantic v2 |
| ASGI server | Uvicorn |
| Unit/component tests | Vitest and React Testing Library |
| Browser tests | Playwright |
| Accessibility tests | axe-core plus manual keyboard/screen-reader checklist |
| Frontend package manager | pnpm with frozen lockfile |
| Python packaging | `dashboard` optional extra and packaged static assets |

Exact compatible versions are frozen in `package.json`, `pnpm-lock.yaml` and
the Python dependency ranges during D0. Renovation of versions requires the
contract, unit and E2E suites.

## 3. Runtime model

Node.js is a build-time dependency only:

```text
pnpm build
    → Next.js static export
    → asset manifest verification
    → copy immutable files into src/datapulse/dashboard/static/
    → include files in Python wheel

pip install "datapulse[dashboard]"
datapulse serve
    → FastAPI/Uvicorn on loopback
    → /api/v1/* serves typed state views
    → /* serves packaged static dashboard
```

The static shell uses query-parameter detail routes so dataset/run identifiers
do not need to be known during static export:

```text
/
/datasets
/dataset?id=<dataset-id>&tab=runs
/run?id=<run-id>&tab=findings&severity=error
```

No Next.js server, Server Actions or SSR behavior is used in dashboard MVP.

## 4. Repository structure

```text
web/
├── package.json
├── pnpm-lock.yaml
├── next.config.ts
├── tsconfig.json
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── datasets/page.tsx
│   ├── dataset/page.tsx
│   ├── run/page.tsx
│   ├── not-found.tsx
│   └── globals.css
├── components/
│   ├── ui/
│   ├── shell/
│   ├── status/
│   ├── datasets/
│   ├── runs/
│   ├── findings/
│   ├── comparisons/
│   └── charts/
├── lib/
│   ├── api/
│   ├── contracts/
│   ├── format/
│   ├── i18n/
│   ├── routes/
│   └── theme/
└── tests/

src/datapulse/dashboard/
├── __init__.py
├── command.py
├── app.py
├── config.py
├── security.py
├── errors.py
├── discovery.py
├── pagination.py
├── view_models.py
├── routes/
│   ├── health.py
│   ├── datasets.py
│   ├── runs.py
│   └── baselines.py
└── static/
```

Python tests live under `tests/unit/dashboard`,
`tests/integration/dashboard` and `tests/e2e/dashboard`.

## 5. Dependency direction

```text
React views
    → generated API types
    → dashboard API
        → dashboard view-model adapters
        → core report models / run store / baseline resolver and store

core monitor
    → no FastAPI, React or dashboard imports
```

The dashboard may adapt core data for bounded list responses. A run report
endpoint returns canonical `report-v1` without reinterpreting findings, result,
exit code or comparison decisions.

## 6. Optional installation boundary

`fastapi` and `uvicorn` belong to the Python `dashboard` optional extra. Static
assets may be included in the base wheel, but importing or executing core
commands must not import dashboard dependencies.

The `serve` command performs a lazy dependency check and prints:

```text
Dashboard dependencies are not installed.
Install with: pip install "datapulse[dashboard]"
```

Expected dependency absence exits `2` without traceback.

## 7. Server lifecycle

`datapulse serve` options:

```text
--state-dir PATH
--host 127.0.0.1|::1
--port 0..65535
--no-open
--log-level error|warning|info
```

Startup order:

1. Validate options and dashboard dependencies.
2. Resolve state directory using core path utilities.
3. Generate an in-memory 256-bit CSRF token.
4. Construct FastAPI application with immutable config.
5. Bind loopback socket.
6. Pass the bound socket to Uvicorn to avoid port-selection races.
7. Wait for `/api/v1/health` readiness.
8. Print URL and optionally open the browser.
9. Handle interrupt with bounded graceful shutdown.

The CSRF token and state directory are never logged.

## 8. API design

Version `1` is rooted at `/api/v1`. The authoritative endpoint and payload
contract is [`contracts/dashboard-api-v1.md`](contracts/dashboard-api-v1.md).

Design rules:

* UTF-8 JSON except immutable static assets.
* Snake-case fields matching core report vocabulary.
* ISO 8601 UTC timestamps.
* Opaque cursors.
* Maximum page size 100, default 25.
* Stable ordering before pagination.
* Typed error envelope with correlation ID.
* `Cache-Control: no-store` for API and report responses.
* ETag may be added only when its behavior is contract-tested.

## 9. Discovery and view-model adapters

Discovery uses the core run/report stores. It does not recursively expose the
filesystem.

For every report candidate:

1. Resolve it under the configured state root.
2. Reject symlinks and path escapes.
3. Enforce a report-size limit before parsing.
4. Parse and validate `report-v1`.
5. Derive only documented summary fields.
6. Isolate malformed entries and add a bounded diagnostic.

Dataset latest-run ordering is terminal `completed_at` descending, then run ID
descending. Cursor values encode the ordering tuple and filter fingerprint;
they are URL-safe, opaque and authenticated to detect tampering.

## 10. Frontend data flow

TanStack Query owns all API/server state. React local state is limited to
ephemeral presentation such as an open dialog.

Rules:

* Query keys contain endpoint version, IDs and normalized filters.
* Navigation cancellation propagates through `AbortSignal`.
* Overview and history do not fetch every full report.
* Baseline mutation invalidates dataset, baseline and affected run queries.
* No optimistic baseline success is displayed before the server response.
* Polling is off by default; an active page may use a minimum 30-second interval.

## 11. URL and navigation model

All parameters are parsed through typed schemas with explicit defaults.
Unrecognized values are discarded and the canonical URL is replaced without
adding a history entry.

Shareable parameters include:

```text
dataset/run ID
tab
severity/stage/code/column filters
result/time filters
sort
cursor
```

Theme and language are user preferences, not investigative context, and remain
in `localStorage`.

## 12. Visual system

The interface is an operational monitoring tool, not a marketing dashboard.

Principles:

* Dense but calm information hierarchy.
* Neutral surfaces with restrained semantic colors.
* Status text and icon always accompany color.
* Tabular numbers use tabular glyphs.
* IDs/checksums use a readable monospace face and explicit copy control.
* Error/fatal information appears before decorative metrics.
* Empty and unavailable values have distinct labels.

Core components:

```text
AppShell, Sidebar, Breadcrumbs, PageHeader
StatusBadge, SeverityBadge, MetricCard
DataTable, FilterBar, Pagination
FindingList, FindingDetail
SchemaDiff, ProfileTable
TimeSeriesChart, AccessibleChartTable
BaselineCard, ConfirmBaselineDialog
LoadingSkeleton, EmptyState, ErrorState, PartialDataBanner
```

Design tokens live in CSS variables and map through Tailwind. Component source
from shadcn/ui is reviewed and committed; remote registries are not fetched at
runtime.

## 13. Tables and charts

TanStack Table controls filtering/sorting/pagination presentation while server
pagination remains authoritative for run history.

ECharts adapters receive already-normalized series. Charts:

* Use SVG when series size remains bounded.
* Disable non-essential animation for reduced motion.
* Provide textual summary and equivalent table.
* Represent missing values as gaps.
* Use locale formatting only for labels, never machine values.

No chart receives raw source rows.

## 14. Localization

Message dictionaries are checked-in TypeScript objects:

```text
web/lib/i18n/messages.vi.ts
web/lib/i18n/messages.en.ts
```

Vietnamese is always the first-run default. English is used only after explicit
selection. CI asserts identical keys, no empty strings and no untranslated
machine status labels.

Dates use `Intl.DateTimeFormat`; counts use `Intl.NumberFormat`. IDs, finding
codes, rule IDs, checksums and raw evidence are never localized.

## 15. Accessibility

Automated coverage is necessary but not sufficient. Each milestone verifies:

* Landmark and heading structure.
* Keyboard order and no traps.
* Visible focus.
* Accessible names and error associations.
* Live-region announcements.
* Contrast tokens.
* 360px layout and 200% zoom.
* Reduced motion.
* Chart table alternatives.

The D5 release checklist includes manual NVDA/Firefox on Windows and one
VoiceOver/Safari pass on macOS when available.

## 16. Security model

The dashboard trusts the local user but not source-controlled dataset content
or arbitrary websites open in the same browser.

Controls:

* Loopback-only bind allowlist.
* No CORS middleware.
* Same-origin mutation validation.
* Per-process CSRF token required in `X-DataPulse-CSRF`.
* JSON content type required for mutations.
* CSP permits only packaged scripts/styles and same-origin API connections.
* `X-Content-Type-Options: nosniff`.
* `frame-ancestors 'none'`.
* Referrer policy `no-referrer`.
* All report values rendered as text.
* No snapshot/static filesystem browsing endpoint.
* Sanitized typed error responses.

The bootstrap response exposes the CSRF token to the same-origin application.
Same-origin policy prevents unrelated pages from reading it.

## 17. Baseline mutation

The API calls the core baseline service with:

```text
dataset_id
target_run_id
expected_baseline_run_id
acceptance_mode = manual
```

It does not reimplement eligibility or precedence. Conflict, ineligible,
not-found, lock-timeout and persistence failures have distinct error codes.

The UI confirmation has no default destructive focus and disables submission
while pending. After success it displays the server-returned pointer.

## 18. Error and degraded states

API error envelope:

```json
{
  "error": {
    "code": "dataset_not_found",
    "message": "Dataset was not found.",
    "correlation_id": "..."
  }
}
```

Expected errors have no traceback in response. Internal details are written only
to local logs according to the selected log level and must be redacted.

The frontend distinguishes:

```text
loading
empty
not found
partial data
expected API error
offline/server stopped
unexpected UI error boundary
```

## 19. Performance budgets

On the documented reference fixture:

* Initial compressed JavaScript target: at most 350 KiB, excluding lazily loaded
  ECharts modules.
* Overview API p95 target: under 500 ms for 100 datasets/5,000 runs on a typical
  development laptop.
* Initial usable view target: under 2 seconds after local server readiness.
* No list endpoint returns more than 100 items.
* No API response returns raw snapshots or unbounded finding history.

Budgets are release targets, not semantic guarantees. Measurements and fixture
hardware are recorded in CI artifacts.

## 20. Testing strategy

### Contract

* API models and generated TypeScript types stay synchronized.
* Every canonical core golden report renders.
* Error codes are registered and stable.
* Static export contains required routes and manifest.

### Python unit/integration

Server configuration, discovery, ordering, pagination, malformed isolation,
security headers, CSRF/origin checks and baseline-store integration.

### Frontend unit/component

URL parsing, formatting, status mappings, filters, empty/error states, tables,
charts and mutation flows.

### Browser E2E

Scenarios in [`acceptance/end-to-end-scenarios.md`](acceptance/end-to-end-scenarios.md)
run against a packaged static export and isolated state directory.

### Accessibility

axe-core on every primary page plus manual keyboard and release screen-reader
checks.

## 21. Cross-feature sequencing

* D0 may start after core M0 contracts are frozen.
* D1 shell/API may run alongside core M1A.
* D2/D3 integration requires valid core `report-v1` fixtures.
* D4 baseline mutation requires the core M3 baseline service.
* D5 wheel release requires the core version selected for compatibility.

The core `v0.1.0` release is not blocked by this optional feature.

## 22. Review and release gates

D0 implementation may begin after:

* Dashboard scope, stack and route model are approved.
* API versioning and producer-contract dependencies are accepted.
* Node-build/Python-runtime boundary is accepted.

Dashboard MVP may release only after:

* Every acceptance ID maps to a passing named test.
* Static assets are reproducible and included in installed wheels.
* Runtime succeeds with Node.js absent.
* Security and accessibility release checks pass.
* Baseline mutation uses the core store under concurrency tests.
