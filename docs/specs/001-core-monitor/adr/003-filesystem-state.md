# ADR-003 — Filesystem State for MVP

**Status:** Accepted

## Decision

Store snapshots, runs, reports and baseline pointers on the local filesystem.

## Rationale

This keeps local/CI execution infrastructure-free and makes evidence directly
inspectable.

## Consequences

Atomic writes, cross-platform locks and explicit state schemas are required.
SQLite is deferred until queryable historical views are needed.
