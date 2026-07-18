# DataPulse Local Dashboard — Ordered Tasks

Tasks are sequential unless dependencies explicitly allow parallel work. A task
is complete only with its named acceptance tests and documentation.

## D0 — Contracts and build foundation

**Context:** `README.md`, `spec.md`, `plan.md`, API contract, ADR-D001–D003.

- [ ] D001 Add `dashboard` Python optional dependency group.
- [ ] D002 Add `web/` pnpm workspace and frozen lockfile.
- [ ] D003 Configure strict TypeScript and import boundaries.
- [ ] D004 Configure Next.js static export and deterministic build output.
- [ ] D005 Configure Tailwind CSS tokens and base layers.
- [ ] D006 Initialize reviewed shadcn/ui component source.
- [ ] D007 Configure Vitest and React Testing Library.
- [ ] D008 Configure Playwright browser project.
- [ ] D009 Configure frontend lint/format/type-check commands.
- [ ] D010 Define dashboard API Pydantic models.
- [ ] D011 Generate a deterministic OpenAPI 3.1 snapshot and assert it matches the normative API contract.
- [ ] D012 Generate and check in TypeScript API client types.
- [ ] D013 Add stale-generated-client CI detection.
- [ ] D014 Define registered API/eligibility error codes.
- [ ] D015 Add static export asset manifest generator.
- [ ] D016 Copy verified export into Python package during build.
- [ ] D017 Add wheel static-asset inclusion smoke test.
- [ ] D018 Verify D0 build, contract, lint and type-check exit condition.

## D1 — Local server and application shell

**Context:** requirements 01 and 05, API sections 1–3, ADR-D002–D004.

- [ ] D019 Add lazy `datapulse serve` command registration.
- [ ] D020 Implement serve option validation and state-dir resolution.
- [ ] D021 Implement loopback-only host policy.
- [ ] D022 Implement pre-bound socket and port-zero selection.
- [ ] D023 Construct immutable dashboard server config.
- [ ] D024 Implement FastAPI application factory.
- [ ] D025 Implement health and bootstrap routes.
- [ ] D026 Implement per-process CSRF token generation.
- [ ] D027 Add security and no-store response headers.
- [ ] D028 Mount packaged static assets and not-found fallback.
- [ ] D029 Implement readiness wait and optional browser opening.
- [ ] D030 Implement graceful interrupt shutdown.
- [ ] D031 Add expected missing-extra/port-conflict CLI errors.
- [ ] D032 Build AppShell, landmarks, skip link and primary navigation.
- [ ] D033 Implement typed URL parameter parsing and canonicalization.
- [ ] D034 Implement breadcrumbs, not-found and application error boundary.
- [ ] D035 Implement theme preference and system-theme synchronization.
- [ ] D036 Implement Vietnamese/English dictionaries and key parity test.
- [ ] D037 Add DFR-001/DFR-002 server and browser tests.
- [ ] D038 Verify D1 one-command shell exit condition.

## D2 — Overview and datasets

**Context:** requirement 02, API sections 4–6, core state/report contracts.

- [ ] D039 Implement bounded report-candidate enumeration.
- [ ] D040 Implement symlink/path-containment checks.
- [ ] D041 Implement report size preflight and `report-v1` validation.
- [ ] D042 Implement malformed-entry isolation and diagnostics.
- [ ] D043 Implement deterministic latest-run resolver.
- [ ] D044 Implement opaque authenticated cursor codec.
- [ ] D045 Implement dataset summary view-model adapter.
- [ ] D046 Implement `GET /datasets`.
- [ ] D047 Implement `GET /datasets/{dataset_id}`.
- [ ] D048 Implement filtered paginated dataset run history.
- [ ] D049 Add discovery/order/filter/pagination integration tests.
- [ ] D050 Build Overview status metrics and partial-data banner.
- [ ] D051 Build searchable/filterable dataset table.
- [ ] D052 Build empty, loading and dataset-not-found states.
- [ ] D053 Build Dataset detail header and latest-run summary.
- [ ] D054 Build run-history table with URL filters and pagination.
- [ ] D055 Build row/finding history series adapters.
- [ ] D056 Build accessible history chart and equivalent table.
- [ ] D057 Add DFR-003/DFR-004 component and browser tests.
- [ ] D058 Verify D2 dataset-triage exit condition.

## D3 — Runs, findings and comparisons

**Context:** requirement 03, API sections 7–8, core report schema/finding registry.

- [ ] D059 Implement run lookup and bounded run-summary adapter.
- [ ] D060 Implement `GET /runs/{run_id}`.
- [ ] D061 Implement validated canonical report response/download.
- [ ] D062 Add run/report not-found and malformed-report API tests.
- [ ] D063 Build Run detail shell and summary tab.
- [ ] D064 Build status/severity/stage primitives with text and icons.
- [ ] D065 Build Finding explorer table/list responsive variants.
- [ ] D066 Implement finding filters and URL synchronization.
- [ ] D067 Build bounded finding detail and safe copy actions.
- [ ] D068 Build structured read-only canonical JSON viewer.
- [ ] D069 Build Profile table preserving original column order.
- [ ] D070 Build SchemaDiff added/removed/reordered/type sections.
- [ ] D071 Build checksum and row-count comparison panels.
- [ ] D072 Implement unavailable/not-evaluated comparison states.
- [ ] D073 Add ECharts modular adapter with reduced-motion behavior.
- [ ] D074 Add accessible chart summaries/data tables.
- [ ] D075 Test passed/failed/fatal/internal golden report rendering.
- [ ] D076 Add XSS/Markdown/source-value rendering tests.
- [ ] D077 Add DFR-005/DFR-006 browser tests.
- [ ] D078 Verify D3 run-investigation exit condition.

## D4 — Baseline actions and UX hardening

**Context:** requirements 04–05, API sections 9–10, ADR-D004–D005.

- [ ] D079 Implement baseline view and eligibility adapters over core services.
- [ ] D080 Implement `GET /datasets/{dataset_id}/baseline`.
- [ ] D081 Implement same-origin and CSRF mutation guards.
- [ ] D082 Implement baseline acceptance through core lock/store.
- [ ] D083 Implement optimistic pointer comparison and conflict response.
- [ ] D084 Add success/ineligible/conflict/timeout/persistence API tests.
- [ ] D085 Build BaselineCard and eligibility-reason presentation.
- [ ] D086 Build accessible confirmation dialog with explicit target identity.
- [ ] D087 Implement pending, success, conflict and retry states.
- [ ] D088 Invalidate and refresh affected TanStack queries after success.
- [ ] D089 Add double-submit and stale-pointer browser tests.
- [ ] D090 Audit semantic headings, landmarks, names and live regions.
- [ ] D091 Audit keyboard order, traps and visible focus.
- [ ] D092 Verify light/dark contrast and non-color status semantics.
- [ ] D093 Verify 360px, tablet, desktop and 200% zoom layouts.
- [ ] D094 Add axe-core primary-page suite.
- [ ] D095 Add security header/CORS/traversal/payload-limit matrix.
- [ ] D096 Add partial-failure and request-cancellation tests.
- [ ] D097 Verify D4 safe-baseline/accessibility exit condition.

## D5 — Packaging and release

**Context:** all dashboard documents and acceptance scenarios.

- [ ] D098 Add packaged-wheel E2E server fixture.
- [ ] D099 Verify installed wheel runs without Node.js available.
- [ ] D100 Add Linux/macOS/Windows dashboard test matrix.
- [ ] D101 Record frontend bundle and API reference performance budgets.
- [ ] D102 Enforce initial bundle budget with ECharts lazy chunk.
- [ ] D103 Run all canonical report compatibility tests.
- [ ] D104 Run full browser E2E scenario suite.
- [ ] D105 Complete manual keyboard checklist.
- [ ] D106 Complete NVDA/Firefox screen-reader pass.
- [ ] D107 Complete VoiceOver/Safari pass when macOS CI/manual host is available.
- [ ] D108 Verify Vietnamese/English copy and formatting.
- [ ] D109 Document installation, serve options and troubleshooting.
- [ ] D110 Document dashboard/core compatibility matrix.
- [ ] D111 Add optional-dashboard release checklist and changelog.
- [ ] D112 Verify Definition of Dashboard MVP Complete.

## Task completion evidence

Every completed task references:

* Changed files.
* Applicable `DFR-*` acceptance IDs and named tests.
* Contract/ADR impact.
* Test, lint, type-check, build and relevant accessibility results.

Changes to API payloads, status semantics or baseline behavior update the
contract and compatibility tests in the same change.
