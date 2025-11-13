# Contributing

Thanks for your interest in contributing! This guide explains how to set up your environment, run tests, and submit changes.

## Development setup

Using uv (recommended):

```bash
# from project root
uv sync
uv run pytest -q
```

Using virtualenv + pip:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install mcp pytest pytest-asyncio
```

## Run

```bash
uv run python server.py
# or
./start.sh
```

## Tests

```bash
uv run pytest tests/ -v
```

## Commit and PR

- Follow conventional, descriptive commit messages
- Include/adjust tests when applicable
- Update documentation if behavior or interfaces change
- Keep PRs focused and small when possible

## Code style

- Python 3.13+
- PEP 8, type hints encouraged
- No unrelated refactors in feature/bugfix PRs

## Reporting issues

Please include:

- Steps to reproduce
- Expected vs. actual behavior
- Environment details (OS, Python version)

See also: CODE_OF_CONDUCT.md and SECURITY.md
