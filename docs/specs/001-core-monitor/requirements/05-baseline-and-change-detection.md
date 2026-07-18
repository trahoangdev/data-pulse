# Baseline and Change-Detection Requirements

**Owns:** FR-010 and FR-014
**State contract:** [`../contracts/filesystem-state-v1.md`](../contracts/filesystem-state-v1.md)

## Baseline model

A baseline is an atomic dataset-scoped pointer to one terminal completed run.
It contains:

* Dataset ID.
* Baseline run ID.
* Snapshot ID/checksum.
* Acceptance mode: `automatic` or `manual`.
* UTC selection timestamp.
* Comparison-subset schema version.

Resolution occurs before current source retrieval. The resolved baseline is
recorded in the current run and never changes during that run.

## Automatic eligibility

Automatic policy is exactly `latest_passing`:

1. Retrieval and parsing succeeded.
2. Canonical JSON was persisted.
3. The run has no `error` or `fatal` findings.
4. Internal failures are ineligible.
5. Warnings remain eligible.
6. `--fail-on warning` does not change eligibility.

The baseline update occurs only after final exit-code calculation and canonical
JSON persistence.

## Manual acceptance

```bash
datapulse baseline show <dataset-id>
datapulse baseline accept <dataset-id> <run-id>
```

Acceptance rejects:

* Unknown dataset/run.
* Run from another dataset.
* Non-terminal run.
* Run without parsed table/comparison subset.
* Run without persisted canonical report.
* Exit code 2 or 3.

Acceptance does not mutate snapshots or reports.

## Concurrency

* Pointer updates are atomic and serialized per dataset.
* A run cannot select itself.
* A failed current run cannot clear/replace the pointer.
* An automatic run cannot overwrite a manual selection made after it began.
* An older automatic run cannot replace a more recently completed eligible run.

Exact lock/write semantics are defined in the state contract.

## FR-010 — Compare with baseline

Comparison detects:

* Snapshot SHA-256 change.
* Row-count change.
* Added and removed exact original column names.
* Declared type changes.
* Inferred type changes, including transitions to/from `unknown`.

Column reordering is metadata only. Rename detection is post-MVP; a rename is
one removal plus one addition.

### First run

With no baseline:

```text
comparisons.status = no_baseline
finding code = comparison.no_baseline
severity = info
```

### Row-count formula

For previous count greater than zero:

```text
percentage = (current - previous) / previous * 100
```

The report records previous/current counts, signed absolute change, signed
percentage and direction.

Special cases:

* Previous 0/current 0: percentage `0`.
* Previous 0/current >0: percentage `null`, direction `increase_from_zero`.
* Percentage thresholds are not evaluated for `increase_from_zero`.
* A finding occurs only when magnitude is strictly greater than the configured
  maximum.
* Threshold comparison uses the exact integer ratio.
* Display uses six decimals and half-even rounding.

### Comparison failures

Comparison errors do not suppress normal validation. They produce non-fatal
`error` findings and make the current run automatically baseline-ineligible.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-010-AC-01 | First run records `no_baseline` and one info finding. |
| FR-010-AC-02 | Baseline is resolved before and remains fixed during the run. |
| FR-010-AC-03 | Checksum, row, column and type comparisons are deterministic. |
| FR-010-AC-04 | Exact original names drive schema comparison. |
| FR-010-AC-05 | Column reordering produces no finding. |
| FR-010-AC-06 | Rename is represented as removed plus added. |
| FR-010-AC-07 | Zero-row denominator cases follow the defined states. |
| FR-010-AC-08 | Exact-threshold change passes; greater magnitude fails. |
| FR-010-AC-09 | Display rounding never changes threshold evaluation. |
| FR-010-AC-10 | Comparison failure preserves non-comparison findings. |
| FR-014-AC-01 | `baseline show` returns pointer metadata and acceptance mode. |
| FR-014-AC-02 | Passing/warning runs become automatic baselines after report persistence. |
| FR-014-AC-03 | Error/fatal/internal runs do not automatically replace baseline. |
| FR-014-AC-04 | An eligible error run can be accepted manually. |
| FR-014-AC-05 | Fatal/internal/incomplete/cross-dataset acceptance is rejected. |
| FR-014-AC-06 | Concurrent pointer updates obey manual/newer-run precedence. |
| FR-014-AC-07 | Pointer update is atomic and leaves no partial JSON. |
