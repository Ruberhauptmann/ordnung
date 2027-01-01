---
project: saboga-api
language: python
skills: slop-audit, self-review, debug-loop, tdd-loop, adr-write
---

## Language: Python

Overridden from the python template: commands run through `just` and
type-checking uses `ty` (not mypy).

Commands:

- QA gate: `just qa` (lint + format + type + test); tests alone: `just test`
- Migrations: `just django-makemigrations`
- Local stack: `make dev` (docker compose: Traefik + Postgres + API)

- Python 3.13 via uv. No print/breakpoint (ruff T20): use the Loki logger
  from `api/logger.py`; typing imports under `if TYPE_CHECKING:`.

## This project

Saboga: a Django + DRF API over BoardGameGeek data — historical rank/rating
data for ranked games plus co-occurrence graphs. ADRs live in `docs/adr/`.

### Repository map

- `api/` — the single Django app: `models.py`, `serializers.py`, `views/` (one
  file per resource), `urls.py` router, `uploads/` (BGG ingestion), `graphs/`
  (networkx), `management/commands/` (sync_bgg, build_graphs)
- `saboga_project/` — Django project (settings, root urls)
- `api-testing/` — docker-compose stacks, Traefik/Prometheus/Grafana config;
  `Makefile` is legacy (conda/MongoDB) — prefer the `justfile`
- `docs/adr/` — architecture decisions; `changelog.d/` — scriv fragments

### Invariants

- One app (`api`). New resources: model → serializer → view in `api/views/` →
  route in `api/urls.py`; non-router endpoints in `SabogaAPIRootView.extra_links`.
- Every endpoint carries `@extend_schema` (drf-spectacular); pagination is
  Link-header based project-wide.
- URLs carry an `/api` prefix (`FORCE_SCRIPT_NAME`); Traefik strips it. Config via env vars (POSTGRES_PASSWORD, BGG_*), set in `api-testing/.env`.
- `DEBUG = True` and a hardcoded `SECRET_KEY` sit in `settings.py`: do not
  rely on env-based settings (known debt).

### Testing philosophy

- Django's own test framework: `just test` runs `manage.py test tests` with
  `saboga_project/settings_test.py` (coverage over `api/`).
- Test DB: in-memory SQLite by default; `SABOGA_TEST_DB=<name>` (e.g. from the
  `saboga-manage` container) targets the dockerized Postgres — the test runner
  creates/drops `test_<name>` (never the seeded `saboga` dev DB; ADR 0011).
- TDD scope: every new endpoint and every bug fix starts with a failing test; `sync_bgg` changes always get one.

### Git conventions

- Commits to `main` are blocked by pre-commit: work on feature branches.
- User-visible changes get a changelog fragment in `changelog.d/`.
- Releases: bump `pyproject.toml` on `release/*`; the GitHub release triggers the GHCR image build.

### Escalation list

Ask before: new dependencies, Django model or migration changes, touching the
release flow or the Traefik/docker stack, changing documented API output.
