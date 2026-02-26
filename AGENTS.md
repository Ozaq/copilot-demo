# AGENTS.md

## Project

**utilz** — A small Python utility library used for demoing AI-assisted development workflows.

- Python 3.12+
- Package manager: [uv](https://docs.astral.sh/uv/)
- Testing: pytest
- Linting: ruff

## Conventions

- **Tests first**: Always write or update tests before changing implementation.
- **Type hints**: All public functions must have full type annotations.
- **Pure functions**: Prefer pure functions with no side effects where possible.
- **Docstrings**: Use Google-style docstrings on all public functions.
- **Small commits**: One logical change per commit, with a clear message.

## Workflow

When asked to improve or implement code, follow this cycle:

1. **Analyze** — Read the code, identify issues, list them.
2. **Plan** — Propose changes, get confirmation before proceeding.
3. **Implement** — Write tests first, then implement. Run `uv run pytest` to verify.
4. **Review** — Summarize what changed and why.

## Commands

```bash
uv sync              # Install dependencies
uv run pytest        # Run tests
uv run ruff check .  # Lint
uv run ruff format . # Format
```
