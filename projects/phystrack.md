---
project: phystrack
language: python
skills: tdd-loop, adr-write, slop-audit
---

## Language: Python

Overridden from the python template: the repo is pre-code (design and plan
docs only, no `pyproject.toml` yet), so the template's commands do not run.
Toolchain once phase 0 lands the package: `uv sync`; test `uv run pytest -q`;
lint/format `uv run ruff check . && uv run ruff format --check .`; types
`uv run mypy src`. The template's style and structure rules still apply.

## This project

PhysTrack: local-first experiment tracking for physics simulation runs
(`design.md`; implementation plan: `plan.md`). SQLite metadata plus
content-addressed artifact blobs; SDK and CLI open the database file
directly, no server process.

### Repository map

- Pre-code: `design.md`, `plan.md`, `AGENTS.md`. Planned `src/phys_track/`:
  `db.py` (schema + migrations), `store.py` (runs/metrics/series/artifacts),
  `sdk.py`, `cli.py`, `ui/` (on-demand dashboard); tests mirror in `tests/`.

### Invariants

- Run params immutable after start; metrics append-only; artifacts
  content-addressed (SHA-256); run ids UUIDv7 (time-sortable).
- The SQLite single file is the system of record; schema or storage-format
  changes need a migration and an ADR in `docs/adr/`.

### Testing philosophy

- pytest in `tests/` mirroring the package; hypothesis for param
  round-tripping; behavior changes start with a failing test.

### Git conventions

- `main` only; imperative commit subjects. Repo not yet initialized; `git init`
  is a phase-0 task in `plan.md`.

### Escalation list

Ask before: new dependencies, deleting working code, storage-format or schema
changes (ADR-gated).
