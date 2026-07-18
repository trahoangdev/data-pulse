# DataPulse VN

DataPulse VN is a local-first CLI and optional dashboard for monitoring public
CSV/XLSX datasets. It stores immutable snapshots, validates declarative YAML
contracts, compares runs with accepted baselines, and produces versioned JSON
and Markdown reports.

> Repository status: implementation scaffold. Public contracts and ordered
> implementation tasks are ready; domain behavior is intentionally introduced
> milestone by milestone.

## Architecture

```text
Dataset YAML + CSV/XLSX
          │
          ▼
  DataPulse Python core
          │
          ├── canonical report-v1 JSON
          ├── Markdown / GitHub summary
          └── filesystem run + baseline state
                         │
                         ▼
            Optional local dashboard
```

## Development setup

Python 3.12+ and Node.js with pnpm are required for development.

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -e ".[dev,dashboard]"
pnpm --dir web install --frozen-lockfile
```

On Linux/macOS, use `.venv/bin/python` instead.

Run the current scaffold:

```bash
datapulse version
datapulse serve --no-open
pnpm --dir web dev
```

Quality gates:

```bash
ruff check .
ruff format --check .
pyright
pytest
pnpm --dir web lint
pnpm --dir web typecheck
pnpm --dir web test
pnpm --dir web build
```

## Specifications

* [Core monitor](docs/specs/001-core-monitor/README.md)
* [Local dashboard](docs/specs/002-dashboard/README.md)
* [Feature map](docs/specs/README.md)

## Project layout

```text
src/datapulse/     Python package and CLI
web/               Next.js static dashboard
tests/             Python tests and fixtures
scripts/           Build and document checks
docs/specs/        Normative feature specifications
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before implementing an ordered task.
