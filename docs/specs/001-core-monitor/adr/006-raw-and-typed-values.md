# ADR-006 — Separate Raw and Typed Values

**Status:** Accepted

## Decision

Preserve raw logical evidence independently from contract-converted Polars
values and conversion-error vectors.

## Rationale

Identifiers such as `"01"` must not be destroyed, and findings must reproduce
source evidence.

## Consequences

Parsed tables consume additional memory and parsers must provide parallel source
kind/row mappings.
