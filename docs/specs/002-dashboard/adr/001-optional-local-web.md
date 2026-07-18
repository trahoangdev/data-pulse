# ADR-D001 — Optional Local Web Consumer

**Status:** Accepted

## Decision

Implement the dashboard as an optional feature that consumes core contracts.
The core package must not import FastAPI or frontend code during ordinary CLI
use.

## Rationale

DataPulse remains useful in CI and headless environments. A web dependency
must not enlarge or destabilize the validation pipeline.

## Consequences

Users install `datapulse[dashboard]`. The core release gate remains independent,
while cross-feature contract compatibility is tested explicitly.
