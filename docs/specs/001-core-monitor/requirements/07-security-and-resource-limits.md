# Security, Privacy and Resource Requirements

**Applies to:** FR-001 through FR-015

Specifications and downloaded files are untrusted input. DataPulse is still a
local CLI acting with the current user's filesystem and network authority; it
does not provide a network sandbox.

## Configuration safety

* Safe YAML scalars/containers only.
* No aliases, merges, custom tags or arbitrary constructors.
* 1 MiB pre-parse size limit.
* Strict unknown-field rejection.
* Validated dataset IDs before path construction.

## Network safety

* HTTP/HTTPS only.
* Mandatory TLS verification.
* Redirect scheme and count enforcement.
* No URL credentials, cookies or interactive authentication.
* Redacted query/header/proxy values.
* Streaming actual decoded-byte size enforcement.

Private IP ranges are not blocked in MVP. CI users must review specifications
and apply runner-level egress restrictions when required.

## File safety

* Temporary files precede atomic commit.
* Remote filenames never determine local paths.
* No overwrite of snapshots/reports.
* XLSX read-only.
* No macros, formula evaluation, external-link traversal or embedded-object
  execution.
* CSV and XLSX row/column/size limits.
* State/report writes use validated IDs and same-directory temporary files.

## Regex safety

Regex uses the linear-time Rust regex engine exposed by Polars. Backreferences
and look-around are unsupported. Python's backtracking `re` engine is not used
for dataset value rules.

## Report privacy

* Complete rows are forbidden.
* Samples are bounded and may be disabled with `sample_limit: 0`.
* Duplicate-row findings expose rows/group counts, not row values.
* Formula expressions are excluded.
* URL query values and credentials are excluded.
* User-controlled Markdown/HTML is escaped.
* Local paths are made relative when possible.

Snapshots intentionally retain complete source bytes. They inherit state
directory permissions and must not be uploaded as CI artifacts without review.

## Failure and debug safety

* Expected input/operational failures become findings.
* Internal reports use a correlation ID and redacted message.
* Default CLI output excludes tracebacks.
* `--debug` may show a traceback but still redacts known credentials.

## Resource defaults

| Resource | Default | Maximum/configuration |
| --- | --- | --- |
| YAML bytes | 1 MiB | Fixed |
| Source bytes | 50 MiB | 1024 MiB |
| HTTP redirects | 5 | 10 |
| Timeout seconds | 30 | 300 |
| CSV rows | 10,000,000 | Positive configured value |
| CSV columns | 10,000 | Positive configured value |
| XLSX uncompressed bytes | 200 MiB | Positive configured value |
| XLSX rows | 1,000,000 | Positive configured value |
| XLSX columns | 1,000 | Positive configured value |
| Finding sample values | 20 | 0 through 100 |

## Security acceptance criteria

| ID | Criterion |
| --- | --- |
| SEC-AC-01 | Unsafe YAML features and oversized YAML are rejected before construction. |
| SEC-AC-02 | Redirect, TLS, credential and decoded-size policies are enforced. |
| SEC-AC-03 | Source-controlled filenames cannot traverse state paths. |
| SEC-AC-04 | XLSX active/external content is never executed/followed. |
| SEC-AC-05 | Catastrophic backtracking syntax is unsupported by the regex engine. |
| SEC-AC-06 | Reports/logs/debug output redact known credentials. |
| SEC-AC-07 | Markdown and GitHub output escape source-controlled content. |
| SEC-AC-08 | Full rows/formulas are absent from report evidence. |
| SEC-AC-09 | Every resource limit has below/equal/above-boundary tests. |
| SEC-AC-10 | Atomic writes leave valid old/new state, never partial JSON. |
