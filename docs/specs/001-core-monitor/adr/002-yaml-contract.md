# ADR-002 — Strict YAML Dataset Contract

**Status:** Accepted

## Decision

Use versioned YAML for user configuration and validate it through strict
Pydantic models plus a published JSON Schema.

## Rationale

YAML is readable and reviewable in Git while remaining accessible to
non-programmers.

## Consequences

Unknown fields, unsafe tags, aliases, merges and duplicate keys are rejected.
Breaking configuration changes require a new `spec_version`.
