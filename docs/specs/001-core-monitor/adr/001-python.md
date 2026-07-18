# ADR-001 — Python 3.12+

**Status:** Accepted

## Decision

Implement the CLI and core engine in Python 3.12 or newer supported versions.

## Rationale

Python provides mature HTTP, tabular, spreadsheet, validation and CLI
ecosystems; it also lowers contribution cost for data practitioners.

## Consequences

Polars handles vector operations, OpenPyXL handles XLSX and strict typing/tests
are required to control dynamic-language risks.
