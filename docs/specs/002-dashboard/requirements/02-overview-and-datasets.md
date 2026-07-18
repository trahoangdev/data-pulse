# Overview and Dataset Requirements

**Owns:** DFR-003 and DFR-004
**API contract:** [`../contracts/dashboard-api-v1.md`](../contracts/dashboard-api-v1.md)

## DFR-003 — Discover and summarize datasets

Dataset discovery reads valid terminal runs and baseline pointers through core
state stores. It ignores temporary files, directory symlinks and non-report
content.

Overview displays:

* Total discovered datasets.
* Counts by latest result.
* Datasets with no accepted baseline.
* Latest completed activity time.
* Searchable, sortable dataset rows.
* A bounded warning banner when malformed state entries were skipped.

The latest run is selected by terminal completion timestamp and then run ID,
matching core deterministic ordering. Summary counts come from canonical report
fields; the UI does not rescan finding semantics.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-003-AC-01 | Discovery returns deterministic datasets from valid terminal state. |
| DFR-003-AC-02 | Temporary, symlinked and unrelated entries are ignored safely. |
| DFR-003-AC-03 | Latest-run selection uses completion timestamp then run ID. |
| DFR-003-AC-04 | Overview counts exactly match returned dataset summaries. |
| DFR-003-AC-05 | Search and status filters are case-insensitive UI operations without altering IDs. |
| DFR-003-AC-06 | Empty state explains how to run the first core check. |
| DFR-003-AC-07 | Skipped malformed entries produce a bounded non-sensitive warning. |

## DFR-004 — Inspect dataset history

Dataset detail includes identity, latest result, accepted baseline, latest
summary metrics and paginated terminal run history.

Run history:

* Defaults to newest first.
* Supports result and time-range filters.
* Uses opaque cursor pagination with a maximum page size of 100.
* Shows run ID, completion time, result, exit code, counts and baseline marker.
* Preserves the stable server ordering when filters change.
* Does not expose snapshot bytes or unredacted configuration.

History charts plot row count and finding counts from returned canonical
reports. Missing profile data produces a gap, never a synthetic zero.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-004-AC-01 | Dataset identity and latest summary match canonical report data. |
| DFR-004-AC-02 | Run history is deterministically ordered and cursor-paginated. |
| DFR-004-AC-03 | Result/time filters return only matching terminal runs. |
| DFR-004-AC-04 | Baseline run is marked from the current pointer. |
| DFR-004-AC-05 | Missing profile values render as unavailable/gaps rather than zero. |
| DFR-004-AC-06 | Dataset-not-found has a typed API error and recoverable UI state. |
| DFR-004-AC-07 | No dataset response exposes raw snapshot content or credentials. |
