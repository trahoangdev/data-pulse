# DataPulse Feature Specifications

This directory contains independently scoped feature specifications. A feature
may depend on a stable contract from another feature, but it must not duplicate
that contract.

| Feature | Status | Purpose |
| --- | --- | --- |
| [`001-core-monitor`](001-core-monitor/README.md) | Ready for implementation review | Local-first dataset retrieval, validation, baseline comparison and canonical reports |
| [`002-dashboard`](002-dashboard/README.md) | Ready for implementation review | Optional local web dashboard over core reports and state |

## Dependency direction

```text
002-dashboard
    → report-v1 and filesystem-state-v1 from 001-core-monitor

001-core-monitor
    → no dashboard dependency
```

Changes to a producer contract must be compatibility-reviewed against every
listed consumer feature.
