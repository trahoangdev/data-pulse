# End-to-End Scenarios

Every scenario runs from an isolated temporary working directory and disables
external network access unless using the in-process mock server.

## E2E-01 — First valid local CSV

```bash
datapulse check tests/fixtures/specs/valid-local-csv.yaml \
  --source-file tests/fixtures/csv/population-v1-valid.csv
```

Assert:

* Exit 0.
* Snapshot/run/JSON/Markdown created.
* Result `PASSED`.
* One `comparison.no_baseline` info finding.
* Automatic baseline points to this run after JSON persistence.

## E2E-02 — Invalid next version

Run E2E-01, then:

```bash
datapulse check tests/fixtures/specs/valid-local-csv.yaml \
  --source-file tests/fixtures/csv/population-v2-invalid.csv
```

Assert:

* Exit 1.
* Missing column, invalid code, duplicate tuple and negative value reported.
* Row-count/schema/checksum changes reported.
* Report names resolved baseline run/checksum.
* Invalid run does not replace passing baseline.

## E2E-03 — Fatal format

Use CSV bytes with an XLSX-configured source.

Assert:

* Retrieved bytes remain an immutable snapshot.
* Exit 2 and result `FATAL`.
* `parse.format_mismatch` finding.
* Profile null and comparisons not evaluated.
* Existing baseline unchanged.

## E2E-04 — Source unavailable

Use mock HTTP 503.

Assert:

* Exit 2.
* Run exists, snapshot/profile absent.
* Redacted HTTP metadata.
* Best-effort canonical JSON exists.
* Existing baseline unchanged.

## E2E-05 — Manual baseline acceptance

Create a parsed exit-1 run, then:

```bash
datapulse baseline accept <dataset-id> <run-id>
datapulse baseline show <dataset-id>
```

Assert manual mode and exact accepted run/checksum. A later automatic run that
began earlier cannot overwrite it.

## E2E-06 — Directory batch

Directory contains pass, validation fail, fatal spec and unrelated files.

```bash
datapulse check-all tests/fixtures/specs/batch/
```

Assert deterministic order, continued execution, every summary row and batch
exit 2.

## E2E-07 — GitHub summary

Set `$GITHUB_STEP_SUMMARY` to a temporary file and run E2E-02.

Assert escaped Markdown is appended once and canonical JSON remains valid.

## E2E-08 — Deterministic replay

Run E2E-01/02 twice in fresh state directories with fixed source/spec/reference
bytes. Normalize only runtime-declared variable fields.

Assert profile, findings, comparison, summary and exit payloads are identical.
