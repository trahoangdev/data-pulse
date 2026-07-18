# ADR-007 — Baselines Reference Completed Runs

**Status:** Accepted

## Decision

A baseline pointer references a terminal parsed run, not merely snapshot bytes.

## Rationale

Change detection needs row/profile/parser/reference metadata and manual
acceptance must be auditable.

## Consequences

Runs persist a comparison subset; failed current runs cannot poison future
comparisons.
