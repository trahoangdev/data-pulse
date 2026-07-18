# ADR-004 — JSON Is the Canonical Report

**Status:** Accepted

## Decision

Use independently versioned JSON as the authoritative report. Derive Markdown
and GitHub summaries from its in-memory model.

## Rationale

Consumers need a stable machine contract while human renderers can evolve.

## Consequences

Canonical JSON persistence is required and fatal on failure. Breaking changes
require a new `report_schema_version`.
