# Shell and Navigation Requirements

**Owns:** DFR-001 and DFR-002

## DFR-001 — Start and stop local dashboard

`datapulse serve` starts a single-user HTTP service over the selected DataPulse
state directory.

Required behavior:

* Default bind address is `127.0.0.1`; IPv6 loopback may be selected explicitly.
* Default port is `8765`; `--port 0` selects an available ephemeral port.
* `--state-dir` follows the core CLI working-directory resolution rule.
* The browser opens after health readiness unless `--no-open` is set.
* Startup prints the loopback URL and resolved state directory.
* `Ctrl+C` performs bounded graceful shutdown.
* Missing dashboard extras produce an actionable install message, not traceback.
* A non-loopback bind value is rejected in dashboard MVP.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-001-AC-01 | Default startup binds only to IPv4 loopback and becomes healthy. |
| DFR-001-AC-02 | Port zero selects and prints a reachable loopback URL. |
| DFR-001-AC-03 | State-directory resolution matches the core CLI rule. |
| DFR-001-AC-04 | Browser launch respects readiness and `--no-open`. |
| DFR-001-AC-05 | Missing extras and port conflicts produce expected actionable errors. |
| DFR-001-AC-06 | Shutdown completes without corrupting state or leaving a child process. |
| DFR-001-AC-07 | Non-loopback binding is rejected. |

## DFR-002 — Navigate and preserve view state

The static shell provides Overview, Datasets and contextual Run/Dataset detail
views. Dataset/run identifiers, selected tabs, filters, sort and pagination are
represented in the URL query string when they affect shareable context.

Requirements:

* Browser Back/Forward restores the prior view.
* Refresh preserves a valid view and recovers invalid parameters safely.
* Unknown routes display a local not-found page with a route to Overview.
* Breadcrumbs expose the current hierarchy.
* Primary navigation has visible labels and a keyboard-visible active state.
* Language and theme preferences persist locally but do not enter core state.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-002-AC-01 | Primary routes and breadcrumbs are keyboard navigable. |
| DFR-002-AC-02 | Back, Forward and refresh preserve valid URL-addressable state. |
| DFR-002-AC-03 | Invalid query parameters fall back without an application crash. |
| DFR-002-AC-04 | Unknown routes provide an accessible recovery action. |
| DFR-002-AC-05 | Theme and language preferences persist only in browser storage. |
| DFR-002-AC-06 | Opening a copied dataset/run URL restores the intended view. |
