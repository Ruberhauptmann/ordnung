# Template: Python

## Language section: Python

Toolchain: `uv`, `ruff` (format + lint), `mypy`, `pytest`. Adapt to what the
project actually uses; a documented deviation beats a silent one.

Commands:

- Install: `uv sync`
- Test: `uv run pytest -q`
- Format + lint check: `uv run ruff check . && uv run ruff format --check .`
- Types: `uv run mypy <package path>`

Style:

- Type hints on all public functions; `Any` needs a comment justifying it.
- `src/` layout; tests mirror the package structure.
- Dataclasses for data, pydantic where validation is the point, enums over
  string constants.
- Errors: raise specific exceptions; never a bare `except`; never swallow.

Structure:

- One module, one responsibility. Package by feature, not by type. No `utils/`
  dumping ground: a helper that earns its keep gets a module and a test.

