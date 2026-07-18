# ADR-D005 — Accessible Visual System

**Status:** Accepted

## Decision

Treat keyboard operation, text alternatives, contrast, zoom, localization and
chart data tables as normative acceptance requirements.

## Rationale

Monitoring status cannot depend on color or pointer input. Accessibility added
after component construction is expensive and incomplete.

## Consequences

Components use semantic primitives, status always has text/icon, automated
axe-core checks run continuously and manual accessibility checks gate release.
