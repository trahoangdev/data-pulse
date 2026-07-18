# ADR-008 — Independent Contract Versions

**Status:** Accepted

## Decision

Version YAML, reports, filesystem comparison subsets and inference policies
independently.

## Rationale

These contracts evolve at different rates and serve different consumers.

## Consequences

Every persisted/canonical artifact records its contract version and breaking
changes require compatibility review.
