# ADR-D003 — FastAPI Core Adapter

**Status:** Accepted

## Decision

Use FastAPI/Pydantic v2 for a versioned same-origin API. Route handlers call
core report, run and baseline services through dashboard adapters.

## Rationale

This keeps filesystem validation and baseline concurrency in Python and avoids
duplicating core behavior in JavaScript.

## Consequences

FastAPI and Uvicorn are optional dependencies. API payloads are versioned,
bounded and contract-tested against generated TypeScript client types.
