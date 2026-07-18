# ADR-D004 — Filesystem State Without Accounts

**Status:** Accepted

## Decision

Dashboard MVP reads the configured local filesystem state and binds to loopback.
It does not add a database, accounts, RBAC or remote hosting.

## Rationale

The core MVP is local-first and filesystem-backed. Hosted identity and
multi-user consistency are materially different products.

## Consequences

Remote binding is rejected. Local browser threats are still addressed through
same-origin policy, CSRF protection, restrictive headers and no raw snapshot
endpoint.
