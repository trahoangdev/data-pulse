# ADR-D002 — Next.js Static Shell

**Status:** Accepted

## Decision

Use React, TypeScript and Next.js App Router as a static export. Node.js is
required to build assets but not to run an installed dashboard.

## Rationale

The UI benefits from React's component model and Next.js project conventions,
while static export lets FastAPI serve one same-origin application from the
Python wheel.

## Consequences

MVP cannot rely on SSR, Server Actions or runtime dynamic route generation.
Dataset and run detail identity is carried in validated query parameters.
Packaged-asset freshness must be checked in CI.
