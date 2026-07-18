# Dashboard API Contract v1

**Base path:** `/api/v1`
**Media type:** `application/json; charset=utf-8`
**Canonical run payload:** core `report-v1`

This contract defines the local dashboard API. Undocumented fields are not
emitted. Breaking changes require a new base-path version.

During D0, Pydantic models generate a deterministic OpenAPI 3.1 snapshot.
Generated TypeScript types consume that checked-in snapshot; compatibility
tests ensure it implements this normative behavior contract.

## 1. Common behavior

### Response headers

Every API response includes:

```text
Cache-Control: no-store
X-Content-Type-Options: nosniff
Referrer-Policy: no-referrer
Content-Security-Policy: default-src 'none'; frame-ancestors 'none'
```

The static application receives its own CSP permitting only packaged same-origin
assets and same-origin API connections.

### IDs and timestamps

* Dataset IDs retain their exact canonical value.
* Run IDs use the core run-ID contract.
* Timestamps are ISO 8601 UTC strings.
* Checksums are lowercase SHA-256 strings.
* Cursors are opaque URL-safe strings and must not be constructed by clients.

### Error envelope

All expected non-2xx responses use:

```json
{
  "error": {
    "code": "dataset_not_found",
    "message": "Dataset was not found.",
    "correlation_id": "6ce4d9cbb6ea4dc6af576b71cc4d1459"
  }
}
```

`message` is safe for display and contains no path, credential, traceback or raw
source value.

Registered error codes:

| Code | HTTP | Meaning |
| --- | ---: | --- |
| `invalid_request` | 400 | Invalid path/query/body value |
| `invalid_cursor` | 400 | Cursor is malformed, tampered or belongs to other filters |
| `origin_rejected` | 403 | Mutation origin is not the served dashboard |
| `csrf_rejected` | 403 | CSRF token missing or invalid |
| `dataset_not_found` | 404 | Dataset is not discoverable |
| `run_not_found` | 404 | Run is not discoverable |
| `report_unavailable` | 404 | Canonical report is absent |
| `baseline_not_found` | 404 | Dataset has no baseline pointer |
| `baseline_ineligible` | 422 | Target run cannot be manually accepted |
| `baseline_conflict` | 409 | Current pointer differs from optimistic expectation |
| `baseline_lock_timeout` | 503 | Core dataset lock could not be acquired |
| `state_unavailable` | 503 | State cannot be read safely |
| `internal_error` | 500 | Unexpected dashboard defect |

Renaming or reinterpreting a code is breaking.

## 2. `GET /health`

Readiness endpoint.

Response `200`:

```json
{
  "status": "ok",
  "api_version": "1"
}
```

It does not expose state paths or CSRF tokens.

## 3. `GET /bootstrap`

Same-origin frontend bootstrap.

Response `200`:

```json
{
  "api_version": "1",
  "csrf_token": "base64url-process-token",
  "default_locale": "vi",
  "supported_locales": ["vi", "en"],
  "capabilities": {
    "baseline_accept": true,
    "raw_report_download": true
  }
}
```

The token exists only in process memory and changes on restart.

## 4. `GET /datasets`

Query parameters:

| Name | Type | Default | Constraint |
| --- | --- | --- | --- |
| `q` | string | absent | Maximum 200 characters |
| `result` | repeated enum | all | `PASSED`, `FAILED`, `FATAL`, `INTERNAL_ERROR` |
| `sort` | enum | `latest_desc` | `latest_desc`, `name_asc`, `name_desc`, `result_asc` |
| `cursor` | string | absent | Opaque |
| `limit` | integer | `25` | 1–100 |

Response `200`:

```json
{
  "items": [
    {
      "dataset_id": "population-vn",
      "name": "Population",
      "description": null,
      "owner": null,
      "tags": ["public"],
      "latest_run": {
        "run_id": "20260718T103000123456Z-550e8400e29b41d4a716446655440000",
        "completed_at": "2026-07-18T10:30:01.000000Z",
        "result": "FAILED",
        "exit_code": 1,
        "row_count": 120,
        "finding_counts": {
          "info": 1,
          "warning": 1,
          "error": 5,
          "fatal": 0
        }
      },
      "baseline_run_id": null
    }
  ],
  "next_cursor": null,
  "total": 1,
  "diagnostics": []
}
```

`total` is the filtered count before pagination. `diagnostics` contains at most
20 sanitized entries:

```json
{
  "code": "malformed_report_skipped",
  "message": "One report was skipped because it is invalid."
}
```

## 5. `GET /datasets/{dataset_id}`

Response `200`:

```json
{
  "dataset_id": "population-vn",
  "name": "Population",
  "description": null,
  "owner": null,
  "tags": ["public"],
  "latest_run": {
    "run_id": "...",
    "completed_at": "2026-07-18T10:30:01.000000Z",
    "result": "FAILED",
    "exit_code": 1,
    "row_count": 120,
    "finding_counts": {
      "info": 1,
      "warning": 1,
      "error": 5,
      "fatal": 0
    }
  },
  "baseline": null
}
```

`latest_run` may be null only when a future compatible discovery source can
describe a dataset without a terminal run; dashboard MVP discovery does not
create such records.

## 6. `GET /datasets/{dataset_id}/runs`

Query parameters:

| Name | Type | Default | Constraint |
| --- | --- | --- | --- |
| `result` | repeated enum | all | Core result enum |
| `completed_from` | timestamp | absent | Inclusive UTC |
| `completed_to` | timestamp | absent | Inclusive UTC, not before `completed_from` |
| `cursor` | string | absent | Opaque |
| `limit` | integer | `25` | 1–100 |

Response `200`:

```json
{
  "items": [
    {
      "run_id": "...",
      "completed_at": "2026-07-18T10:30:01.000000Z",
      "result": "FAILED",
      "exit_code": 1,
      "row_count": 120,
      "column_count": 8,
      "finding_counts": {
        "info": 1,
        "warning": 1,
        "error": 5,
        "fatal": 0
      },
      "is_baseline": false
    }
  ],
  "next_cursor": null,
  "total": 1
}
```

Ordering is `completed_at` descending then `run_id` descending.

## 7. `GET /runs/{run_id}`

Returns a bounded run view used before loading the full report:

```json
{
  "run_id": "...",
  "dataset_id": "population-vn",
  "dataset_name": "Population",
  "started_at": "2026-07-18T10:30:00.000000Z",
  "completed_at": "2026-07-18T10:30:01.000000Z",
  "result": "FAILED",
  "exit_code": 1,
  "finding_counts": {
    "info": 1,
    "warning": 1,
    "error": 5,
    "fatal": 0
  },
  "row_count": 120,
  "column_count": 8,
  "baseline_run_id": "...",
  "is_baseline": false,
  "baseline_eligibility": {
    "eligible": true,
    "reason_code": null
  },
  "report_available": true
}
```

Registered ineligibility reason codes:

```text
not_terminal
unsupported_status
unsupported_exit_code
report_unavailable
dataset_mismatch
```

## 8. `GET /runs/{run_id}/report`

Returns canonical redacted `report-v1` JSON. The response must validate against:

[`../../001-core-monitor/contracts/report-v1.schema.json`](../../001-core-monitor/contracts/report-v1.schema.json)

The API never returns snapshot bytes or an unredacted specification.

Optional query:

```text
download=true
```

adds a safe `Content-Disposition: attachment` filename derived from validated
dataset/run IDs.

## 9. `GET /datasets/{dataset_id}/baseline`

Response `200`:

```json
{
  "state_schema_version": "1",
  "dataset_id": "population-vn",
  "run_id": "...",
  "snapshot_id": "...",
  "snapshot_sha256": "64-lowercase-hex",
  "acceptance_mode": "automatic",
  "selected_at": "2026-07-18T10:30:02.000000Z"
}
```

No pointer returns `404 baseline_not_found`.

## 10. `POST /datasets/{dataset_id}/baseline`

Required headers:

```text
Content-Type: application/json
Origin: <exact served origin>
X-DataPulse-CSRF: <bootstrap token>
```

Request:

```json
{
  "target_run_id": "...",
  "expected_baseline_run_id": null
}
```

`expected_baseline_run_id` is required but nullable. `null` means the client
expects no current baseline.

Success `200` returns the new baseline pointer in the same shape as `GET
/datasets/{dataset_id}/baseline`.

On optimistic conflict, response `409` includes only safe current pointer
identity:

```json
{
  "error": {
    "code": "baseline_conflict",
    "message": "The accepted baseline changed. Review the current baseline and try again.",
    "correlation_id": "..."
  },
  "current_baseline": {
    "run_id": "...",
    "selected_at": "2026-07-18T10:31:00.000000Z"
  }
}
```

## 11. Compatibility

Backward-compatible v1 changes:

* Add a new optional response field.
* Add a new registered error or eligibility reason code.
* Add an endpoint.

Breaking changes:

* Remove/rename/reinterpret a field or code.
* Change ordering or pagination semantics.
* Make an optional field required.
* Change core result/finding/comparison meaning.

Frontend code must tolerate unknown optional fields and unknown future
diagnostic codes while rejecting an unsupported `api_version`.
