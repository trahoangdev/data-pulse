# Contributing

## Before coding

1. Select one ordered task from the owning feature specification.
2. Load only the task's named context pack.
3. Confirm the requirement, contract and acceptance IDs.
4. Avoid editing producer contracts from a consumer task without a
   compatibility test.

## Local checks

Python:

```bash
ruff check .
ruff format --check .
pyright
pytest
```

Dashboard:

```bash
pnpm --dir web lint
pnpm --dir web typecheck
pnpm --dir web test
pnpm --dir web build
```

Documentation:

```bash
python scripts/check_docs.py
```

## Completion evidence

A completed task records:

* Requirement and acceptance IDs.
* Changed files.
* Tests added or updated.
* Lint, type, test and build results.
* Contract or ADR impact.

Do not mark scaffold placeholders as completed product behavior.
