# ADR-005 — No Arbitrary Code in Configuration

**Status:** Accepted

## Decision

YAML may select registered declarative rules but cannot execute/import Python or
evaluate expressions.

## Rationale

This protects CI, reproducibility and specification validation.

## Consequences

Custom plugins are post-MVP and require a separate trust/loading specification.
