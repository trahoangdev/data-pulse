# Filesystem State Contract v1

This document defines MVP state layout, IDs, atomic writes, locking and recovery.

## Base directory

Default state directory is `.datapulse` below the CLI working directory.

```text
.datapulse/
├── snapshots/
│   └── <dataset-id>/<snapshot-id>/
│       ├── source.<ext>
│       └── metadata.json
├── runs/
│   ├── <dataset-id>/<run-id>/run.json
│   └── _invalid/<run-id>/run.json
├── reports/
│   ├── <dataset-id>/<run-id>.json
│   ├── <dataset-id>/<run-id>.md
│   └── _invalid/<run-id>.json
├── baselines/
│   └── <dataset-id>.json
├── locks/
│   └── <dataset-id>.lock
└── tmp/
```

Configured report output may relocate `reports/`; `run.json` records the
authoritative report path.

## IDs

Run and snapshot IDs use:

```text
YYYYMMDDTHHMMSSffffffZ-<uuid4-lowercase-hex>
```

Example:

```text
20260718T103000123456Z-550e8400e29b41d4a716446655440000
```

Properties:

* UTC microsecond prefix.
* 32 lowercase UUID4 hexadecimal characters.
* Filesystem-safe on Linux, macOS and Windows.
* Lexically time-sortable.
* Collision-resistant.
* Collision causes generation retry, never overwrite.

## Atomic JSON/file writes

1. Create a unique temporary file in the destination directory.
2. Write UTF-8 bytes.
3. Flush Python buffers.
4. `fsync` the file where supported.
5. Replace destination with `os.replace`.
6. Best-effort `fsync` the parent directory where supported.

Snapshots/reports use create-new semantics and refuse an existing final path.
Baseline and mutable in-progress run records use atomic replacement.

Cross-filesystem rename is forbidden because temporary files are always created
beside their destination.

## Run lifecycle

Run status:

```text
running
completed
fatal
internal_error
```

* `run.json` is created before specification loading.
* Running updates use atomic replacement.
* Terminal transition occurs once.
* Terminal records are logically immutable.
* Only `completed` exit-0/exit-1 runs can be baseline candidates.
* Comparison subset is stored in `run.json` independently of Markdown.

Required comparison subset:

```text
snapshot checksum
row count
ordered original columns
declared/inferred types
inference policy version
specification checksum
reference version/checksum
result
completion timestamp
```

## Snapshot transaction

* Stream source to a temp file while hashing/counting.
* Write metadata temp JSON only after source stream completes.
* Create final snapshot directory using create-new semantics.
* Move source and metadata into it.
* An incomplete final directory is never returned as committed.
* If directory commit fails, mark run fatal and retain no valid snapshot
  reference.

Implementation may use a staging directory under `tmp/` and atomic directory
rename when supported.

## Dataset lock

Implementation uses `filelock.FileLock`:

```text
.datapulse/locks/<dataset-id>.lock
timeout: 30 seconds
```

The lock protects baseline read/compare-and-set updates, not the entire
download/validation run.

Update protocol:

1. Resolve and record current baseline before retrieval.
2. Complete run and persist canonical JSON.
3. Acquire dataset lock.
4. Re-read current pointer.
5. Apply manual/newer-run precedence.
6. Atomically replace pointer or leave unchanged.
7. Release lock.

Lock timeout produces an expected baseline-state failure. It must not corrupt
the existing pointer.

## Baseline pointer

Required fields:

```json
{
  "state_schema_version": "1",
  "dataset_id": "example",
  "run_id": "...",
  "snapshot_id": "...",
  "snapshot_sha256": "...",
  "acceptance_mode": "automatic",
  "selected_at": "2026-07-18T10:30:00.123456Z"
}
```

Manual acceptance under lock always wins over an automatic update that began
earlier. Automatic comparison uses terminal completion timestamp then run ID as
the tie-breaker.

## Crash and temporary recovery

* Non-terminal `running` records are ignored for baseline selection.
* A later command does not silently mark them terminal.
* Temporary files older than 24 hours may be deleted at startup.
* Cleanup never traverses outside `.datapulse/tmp`.
* Cleanup failures are warnings.
* A dedicated recovery command is post-MVP.

## Permissions

State inherits current-user/default OS permissions. DataPulse does not weaken
permissions. Snapshots may contain full source data and are excluded from the
default CI artifact path.
