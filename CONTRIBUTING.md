# Contributing

Thanks for your interest!

## Dev setup
```bash
pip install -e .
pip install pytest ruff bandit
```

## Before opening a PR
- `ruff check .` — lint
- `pytest -q` — tests

## Adding a rule
Add an `IaCRule` to `src/iacscan/rules.py` (id, title, severity, regex, remediation) and add an
example + a test. Keep patterns precise to avoid false positives.

## Conventions
- Conventional commit messages (`feat:`, `fix:`, `docs:`, `test:`)
