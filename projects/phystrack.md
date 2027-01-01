---
project: phystrack
language: python
skills: tdd-loop, adr-write, slop-audit
---

## Language: Python

`uv sync`; test `uv run pytest -q`; lint/format `uv run ruff check . && uv run ruff format --check .`; types `uv run mypy src` (strict). Core install has no web deps; the dashboard needs `pip install phys-track[ui]`. Dashboard tests use TestClient (httpx2) on tmp_path DBs.

## This project

PhysTrack: local-first experiment tracking for physics simulation runs (`design.md` draft, `plan.md` plan, `PRODUCT.md`, `docs/DESIGN.md`). SQLite + SHA-256 artifact blobs; SDK/CLI open the file directly; only the on-demand read-only dashboard serves HTTP.

### Repository map

- `src/phys_track/`: `db.py` (schema/migrations/UUIDv7), `store.py` (data + queries), `sdk.py` (start_run, buffered metrics), `cli.py` (list/show/compare/export/ui), `exporter.py` (CSV/JSON), `ui/` (routes, templates, vendored static + token `style.css`).
- `tests/` mirrors the package; `examples/ising_sweep.py` dogfoods a sweep. `docs/adr/` ADRs; `docs/DESIGN.md` design system (root `design.md` is the product draft — the names collide on case-insensitive filesystems).

### Invariants

- Params immutable after start; metrics append-only; artifacts content-addressed (SHA-256); run ids UUIDv7.
- The SQLite file is the system of record; schema/storage changes need a migration + ADR in `docs/adr/`.
- Dashboard is read-only, 127.0.0.1, ephemeral port, no daemon, vendored assets (offline).

### Testing philosophy

- pytest mirrors the package; hypothesis for param round-tripping; behavior changes start with a failing test; dashboard routes via TestClient on tmp_path DBs, never the default DB.

### Git conventions

- `main` only; imperative subjects; co-author trailer on commits.

### Escalation list

Ask before: new dependencies, deleting working code, schema/storage-format changes (ADR-gated).

## Design

### Tokens are the law

- All visual values come from `:root` tokens in `src/phys_track/ui/static/style.css`; recorded system in `docs/DESIGN.md` (frontmatter normative). Never hardcode hex/px in templates; add a named token with a reason first. Spacing: 4px grid (4/8/16/24/40/48).

### Reuse before create

- Check `ui/templates/` + `style.css` components first; one button variant exists — a sixth is slop. New components need a named considered alternative.

### Exemplars

- New pages match `ui/templates/runs.html` (filter + hairline run table) and `run_detail.html` (meta grid + tables + plots) in structure and density.

### States and interaction

- Every interactive element has hover/focus-visible/active/disabled in `style.css`; missing focus is a defect. Motion: 180ms cubic-bezier(0.16,1,0.3,1) on background/border only, from tokens.

### Accessibility floor

- Semantic HTML; WCAG AA contrast (verified 4.6–6.1:1); visible 2px focus rings; buttons/inputs min-height 44px; no gradients, glows, or emoji-icons.

### Principles

- One committed color owns the shell (Rail Rule); state colors semantic only. Flat surfaces, no shadows/gradients/grain (Flat Rule). Numbers scan: tabular right-aligned, compact floats in tables, full precision on detail/exports (Tabular Rule). Zero corner radius. Offline end to end (vendored fonts/htmx/Plotly).
