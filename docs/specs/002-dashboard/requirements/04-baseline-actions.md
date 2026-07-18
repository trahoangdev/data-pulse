# Baseline Action Requirements

**Owns:** DFR-007
**Core state contract:** [`../../001-core-monitor/contracts/filesystem-state-v1.md`](../../001-core-monitor/contracts/filesystem-state-v1.md)

## DFR-007 — Show and accept a baseline

Dashboard baseline state is read through the core baseline resolver. Acceptance
uses the same core store, lock, eligibility and precedence rules as
`datapulse baseline accept`; it never edits pointer JSON directly.

The UI shows:

* Current accepted run, snapshot checksum, mode and selected time.
* Whether the viewed run is eligible for manual acceptance.
* Why an ineligible run cannot be accepted.
* A comparison between viewed and current baseline before confirmation.

Acceptance requires:

1. An eligible terminal run.
2. Explicit confirmation naming the dataset and shortened run ID.
3. Same-origin JSON request with the session CSRF header.
4. `expected_baseline_run_id` optimistic-concurrency value.
5. Re-fetch of baseline and dataset data after success.

A stale expected pointer returns `409 baseline_conflict`; the UI keeps the
user's context, shows the new pointer and requires a fresh confirmation.

### Acceptance criteria

| ID | Criterion |
| --- | --- |
| DFR-007-AC-01 | Baseline display matches the current core pointer exactly. |
| DFR-007-AC-02 | Eligibility and rejection reasons match core baseline rules. |
| DFR-007-AC-03 | Confirmation identifies dataset and target run. |
| DFR-007-AC-04 | Successful acceptance uses the core lock/store and refreshes views. |
| DFR-007-AC-05 | Stale expected pointer returns 409 and cannot overwrite the new baseline. |
| DFR-007-AC-06 | Missing/invalid CSRF header or origin cannot mutate baseline state. |
| DFR-007-AC-07 | Double submission is disabled while a request is pending. |
| DFR-007-AC-08 | API or persistence failure leaves the existing pointer intact and is recoverable. |
