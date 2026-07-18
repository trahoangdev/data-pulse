# Dashboard End-to-End Scenarios

Every scenario uses an isolated state directory, packaged static assets and a
loopback-only server.

## DE2E-01 — Empty first launch

Run `datapulse serve --state-dir <empty> --port 0`.

Assert health, printed URL, empty-state guidance, keyboard navigation and clean
shutdown.

## DE2E-02 — Overview triage

Load mixed pass/fail/fatal/internal fixtures.

Assert exact status counts, deterministic dataset order, search/filter behavior
and a recoverable malformed-entry banner.

## DE2E-03 — Dataset history

Open a copied dataset URL, filter result/time range and paginate.

Assert stable URL state, Back/Forward behavior, baseline marker and history
gaps for missing profiles.

## DE2E-04 — Failed run investigation

Open the core failed golden report.

Assert summary counts, default finding order, combined filters, safe evidence,
schema comparison and accessible chart table.

## DE2E-05 — Fatal and internal reports

Open fatal and internal golden reports.

Assert unavailable sections are distinct from zero/unchanged and no page
crashes on nullable contract sections.

## DE2E-06 — Safe report content

Load content-safety values.

Assert no script/HTML/Markdown execution, safe copy allowlist and exact redacted
report download.

## DE2E-07 — Baseline acceptance

Open an eligible non-baseline run, confirm and accept.

Assert core pointer update, refreshed views, manual mode and disabled double
submission.

## DE2E-08 — Concurrent baseline conflict

Change the baseline between dialog open and submit.

Assert `409 baseline_conflict`, preservation of the newer pointer and required
fresh confirmation.

## DE2E-09 — Accessibility and responsive workflow

Complete overview → dataset → run → findings → baseline using keyboard at 360px
and 200% zoom.

Assert no serious/critical axe violations, visible focus, live announcements and
no loss of primary action.

## DE2E-10 — Packaged runtime without Node

Install the built wheel in a clean environment without Node.js and run the
dashboard.

Assert static assets, API, navigation and report views work without a Node
process or network asset fetch.
