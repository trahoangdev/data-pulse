# Dashboard Fixture Catalog

Fixtures are fictional, deterministic and contain no raw personal data.

## State packs

```text
tests/fixtures/dashboard/
├── empty-state/
├── one-passed-dataset/
├── mixed-results/
├── history-5000-runs/
├── no-baseline/
├── baseline-conflict/
├── malformed-report-among-valid/
├── symlink-and-traversal/
└── inaccessible-state/
```

State packs are generated from core store helpers rather than hand-creating
invalid internal records, except fixtures explicitly testing malformed state.

## Canonical reports

Reuse the four producer-owned golden reports:

```text
../../001-core-monitor/examples/report-passed.json
../../001-core-monitor/examples/report-failed.json
../../001-core-monitor/examples/report-fatal.json
../../001-core-monitor/examples/report-internal.json
```

Consumer tests must not fork or silently edit these files.

## Content-safety values

Include dataset, column, rule and finding text containing:

```text
HTML tags
Markdown links/images
quotes and backticks
Vietnamese combining characters
right-to-left sample text
very long bounded labels
path separators and traversal tokens
```

Expected rendering is text-only and never executable markup.

## Responsive/performance data

Generate:

* 100 datasets with 5,000 total terminal runs.
* 100-item maximum API pages.
* Profiles with 200 columns.
* Reports with bounded maximum findings/samples permitted by core contracts.

Performance fixtures record their generation seed and sizes.
