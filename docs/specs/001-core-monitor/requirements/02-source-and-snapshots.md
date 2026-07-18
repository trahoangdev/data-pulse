# Source and Snapshot Requirements

**Owns:** FR-002 and FR-003
**State contract:** [`../contracts/filesystem-state-v1.md`](../contracts/filesystem-state-v1.md)

## FR-002 — Retrieve source

DataPulse retrieves HTTP/HTTPS or local bytes into a temporary file, enforcing
limits before committing a snapshot.

### HTTP behavior

* Only HTTP and HTTPS schemes are allowed.
* URL username/password components are rejected.
* Authentication, cookies and interactive login are unsupported.
* TLS verification is mandatory.
* Redirects default to 5 and are configurable from 0 through 10.
* Redirect loops and redirects to unsupported schemes are fatal.
* Final non-2xx responses are fatal.
* `timeout_seconds` defaults to 30, is greater than 0 and at most 300.
* The configured value applies to connect, read and total timeout categories.
* Downloads are streamed and never accumulated as one unbounded byte string.
* Transfer-content decoding occurs before bytes are persisted.
* The actual decoded-byte count is authoritative for the size limit.
* `Content-Length` is an early rejection hint, not proof of final size.

Allowlisted HTTP metadata is:

```text
Content-Type
Content-Length
Content-Encoding
ETag
Last-Modified
final sanitized URL
```

Query values, URL user information, cookies, authorization values and proxy
credentials are excluded from state, logs and reports.

### Local behavior

* YAML local paths are specification-relative.
* CLI override paths are working-directory-relative.
* The resolved source is a regular file.
* Symlinks to regular files are allowed; configured and resolved paths are
  recorded using portable relative representations when possible.
* The file is opened read-only and streamed through the temporary snapshot flow.
* A detectable size or modification-time change during copy is fatal.

### Size limits

`max_size_mb` defaults to 50 and may be at most 1024. All `*_mb` fields use MiB:

```text
1 MiB = 1,048,576 bytes
```

The limit applies to remote decoded entity bytes and local copied bytes.

### Failure behavior

* Partial files remain temporary and are never valid snapshots.
* Temporary files are removed best-effort.
* Expected retrieval failures become fatal findings, not internal exceptions.
* A run remains reportable even when no snapshot exists.

## FR-003 — Store immutable snapshot

Every successfully retrieved source is committed as a snapshot, including a
file that later fails format validation or parsing.

Logical path:

```text
.datapulse/snapshots/<dataset-id>/<snapshot-id>/
├── source.<configured-extension>
└── metadata.json
```

Snapshot metadata contains:

* Snapshot and dataset IDs.
* Source type and sanitized location.
* UTC retrieval timestamp.
* Stored byte size.
* SHA-256 of stored bytes.
* Allowlisted HTTP metadata where applicable.

### Snapshot guarantees

* SHA-256 is calculated while streaming.
* Temporary content and metadata are committed atomically where the host
  filesystem permits.
* Snapshot paths never derive from a remote filename.
* Existing snapshot directories are never overwritten.
* Identical retrievals produce separate snapshot records with the same checksum.
* Snapshot metadata is immutable after commit.
* Profile, row count, findings and reports belong to the run, not the snapshot.

## Acceptance criteria

| ID | Criterion |
| --- | --- |
| FR-002-AC-01 | HTTP and HTTPS direct retrieval succeeds. |
| FR-002-AC-02 | Redirects succeed within the limit. |
| FR-002-AC-03 | Redirect loops, excessive redirects and unsupported redirect schemes are fatal. |
| FR-002-AC-04 | URL credentials are rejected and sensitive URL components are redacted. |
| FR-002-AC-05 | TLS verification cannot be disabled by YAML. |
| FR-002-AC-06 | Connect/read/total timeout is enforced. |
| FR-002-AC-07 | Non-2xx final status is fatal. |
| FR-002-AC-08 | Declared and actual decoded-size limits are enforced. |
| FR-002-AC-09 | A server without `Content-Length` cannot bypass the size limit. |
| FR-002-AC-10 | Local regular files and symlinked regular files are supported. |
| FR-002-AC-11 | A local file modified during copy is rejected. |
| FR-002-AC-12 | Partial and failed downloads never become snapshots. |
| FR-002-AC-13 | Only allowlisted, redacted HTTP metadata is persisted. |
| FR-003-AC-01 | A successfully retrieved file is committed once with SHA-256 metadata. |
| FR-003-AC-02 | A parse-invalid retrieved file still has an immutable snapshot. |
| FR-003-AC-03 | Two same-second runs receive distinct snapshot IDs and paths. |
| FR-003-AC-04 | Identical bytes create separate records with equal checksums. |
| FR-003-AC-05 | Existing snapshots are never overwritten. |
| FR-003-AC-06 | Source filenames cannot escape or influence the snapshot directory. |
| FR-003-AC-07 | Run-derived profile data is absent from snapshot metadata. |
