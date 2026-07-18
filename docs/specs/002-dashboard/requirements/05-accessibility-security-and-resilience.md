# Accessibility, Security and Resilience Requirements

**Owns:** DFR-008 and DFR-009

## DFR-008 — Accessible responsive UI

The target is WCAG 2.2 AA for the documented primary workflows.

Requirements:

* Semantic landmarks, headings, labels and native controls.
* Complete keyboard operation without keyboard traps.
* Visible focus and skip-to-content link.
* Text/icon status in addition to color.
* Minimum AA contrast in light and dark themes.
* Layout usable from 360 CSS pixels through wide desktop screens.
* Usable at 200% browser zoom without loss of primary actions.
* Screen-reader announcements for loading, errors and mutation results.
* System reduced-motion preference respected.
* Vietnamese is default; English is selectable. Missing keys fail CI.
* Dates use selected locale while machine IDs/checksums remain exact.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-008-AC-01 | Primary journeys complete using keyboard only. |
| DFR-008-AC-02 | Automated accessibility checks have no serious/critical violations. |
| DFR-008-AC-03 | Status remains understandable in monochrome and high contrast. |
| DFR-008-AC-04 | Light/dark themes meet contrast tokens and preserve focus visibility. |
| DFR-008-AC-05 | 360px and 200% zoom retain content and primary actions. |
| DFR-008-AC-06 | Loading, error and baseline outcomes are announced accessibly. |
| DFR-008-AC-07 | Vietnamese/English dictionaries have identical complete keys. |
| DFR-008-AC-08 | Locale formatting never alters IDs, codes or checksums. |

## DFR-009 — Protect local state and degrade safely

Security requirements:

* Loopback binding only and no permissive CORS.
* Same-origin verification plus per-process CSRF token for mutations.
* Restrictive response headers including CSP, `nosniff` and no framing.
* No raw snapshot endpoint or filesystem-path query endpoint.
* Dataset/run identifiers are validated and resolved through core stores.
* Symlinks and traversal cannot escape the configured state directory.
* API errors never include stack traces, credentials or raw source values.
* Canonical reports are validated before use; malformed reports are isolated.
* Pagination, response size and polling frequency are bounded.
* Read endpoints never mutate or repair core state.

Resilience requirements:

* Loading, empty, partial-data and error states are distinct.
* One malformed report does not prevent other datasets from loading.
* Aborted navigation cancels obsolete requests.
* Baseline mutation failure never receives optimistic success treatment.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-009-AC-01 | Loopback/CORS/security-header behavior matches the contract. |
| DFR-009-AC-02 | Traversal, symlink and unknown-ID attempts cannot escape state. |
| DFR-009-AC-03 | No endpoint returns raw snapshots or arbitrary filesystem files. |
| DFR-009-AC-04 | Malformed reports are isolated with bounded sanitized diagnostics. |
| DFR-009-AC-05 | API errors exclude traceback, secrets and unredacted source data. |
| DFR-009-AC-06 | Page size, payload size and polling limits are enforced. |
| DFR-009-AC-07 | Read endpoints have no state side effects. |
| DFR-009-AC-08 | Partial failure preserves navigation to unaffected datasets. |
| DFR-009-AC-09 | Obsolete browser requests are canceled or ignored safely. |
