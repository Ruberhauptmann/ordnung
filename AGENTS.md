# AGENTS.md: ordnung

This repository is governed by its own system. Its sections compose from
`core/` and `templates/`; do not hand-edit composed parts. Changes to behavior
happen in the central source files.

## This project

ordnung is a context-and-governance system for AI-assisted coding: instruction
files and skills that keep coding agents consistent. The runtime code is the
`ordnung` CLI (`src/ordnung/`) and `evals/score.py`; both obey these rules. This repo must not become its own
slop case study: files short, scannable, under the core budgets.

### Repository map

- `core/` — the law: universal working rules and slop budgets every governed project inherits.
- `templates/` — per-language sections, the ADR, project-section, and design-section templates.
- `skills/` — portable workflows (agentskills.io format): slop-audit, project-onboarding, self-review, debug-loop, adr-write, tdd-loop, design-review.
- `projects/` — per-project deltas, one file per governed repository.
- `src/ordnung/` — the CLI: compose and check governed AGENTS.md files.
- `tests/` — the CLI's pytest suite.
- `evals/` — governance evals: fixture repo, canary tasks, the scoring script.

### Invariants

- Composed files (any governed project's AGENTS.md) are generated, never
  hand-edited; edits go to `core/`, `templates/`, or the project delta.
- `evals/fixture-agents.md` is composed: `ordnung compose --project fixture`.
- Skills stay portable: no tool-specific behavior, no single agent's internals.
- Every `skills/*/SKILL.md` carries `name` (matching its directory) and
  `description` frontmatter.

### Commands

- Test: `uv run pytest -q`
- New project: `ordnung init <name> --repo <path> [--language <lang>]`
- Compose the fixture's AGENTS.md: `ordnung compose --project fixture
  --output evals/fixture-agents.md`
- Drift gate: `ordnung check --project fixture --output evals/fixture-agents.md`
- In a governed repo: `ordnung check` (project inferred from the AGENTS.md
  title) covers drift, budget, and declared-skills sync
- Validate skills: check every `skills/*/SKILL.md` for required frontmatter.

### Git conventions

- Main branch: `main`. One logical change per commit, imperative subject line.

### Escalation list

Ask the owner before: changing core rules, budgets, or the banned list;
introducing a new governance concept; deprecating a skill. Everything here
propagates into every governed project.

## Definition of done

The universal definition from `core/AGENTS.core.md` applies. For this repo
specifically: composed sections match the central sources, documented commands
exist, and cross-links between files resolve.
