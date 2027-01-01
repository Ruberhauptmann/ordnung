# AGENTS.md: fixture

> Composed by `ordnung compose` from the ordnung sources. Do not hand-edit; change core, templates, or the project delta instead.

## How you work

- Read before you write. Inspect the files you will touch, and their neighbors,
  before changing anything.
- The task is the contract. Every hunk in your diff must serve it. No drive-by
  refactors, no "while I'm here" fixes; if you notice something unrelated, note
  it in your final message and move on.
- Existing style wins. The conventions of the file you are editing beat your
  personal preferences, every time.
- Small steps. Land one working increment, run the checks, then continue.
- Behavior changes get their failing test first when feasible: write the test,
  watch it fail for the expected reason, then implement (see the tdd-loop
  skill). A test that has never failed proves nothing.
- When you break a rule, say so and why, in one sentence.
- Decisions with a rejected alternative worth naming get an ADR in `docs/adr/`
  (see the adr-write skill). If your change contradicts an accepted ADR, stop
  and propose superseding it; never quietly code around it.

## Code quality, non-negotiable

- No dead code: no commented-out blocks, no unused imports, exports, or
  parameters, nothing "kept for later".
- No speculative generality: no parameters, flags, abstractions, or
  configuration that nothing uses yet.
- Files stay focused. If a file exceeds its budget (see the slop rules), propose
  a split; do not keep appending.
- Delete rather than disable. Remove a feature together with its tests, docs,
  and references.
- Green before done: format, lint, type checks, and tests all pass before you
  report completion. Never mark a test skipped to get there.

## Definition of done

A change is done when:

1. All checks pass.
2. The diff is minimal, and each hunk is explainable in one line.
3. Nothing is half-finished: no TODOs without a stated follow-up, no stubs
   without a note.
4. Documentation the change touches is still true, including every command
   referenced in `AGENTS.md`.

If any of these fail, you are not done. Say what is missing instead of claiming
completion.

## Banned

- Expanding scope beyond the task.
- Rewriting working code for taste.
- Adding a dependency without saying what it replaces.
- Empty changes: renames, reformat-only or "modernization" hunks.
- Weakening a test to make it pass.

Slop is quality drift: code that keeps working while quietly getting worse.
These budgets make drift visible and reviewable. Numbers are defaults; a project
may override them in its own section, with a reason.

## Budgets

| Thing | Default budget | Over budget |
|---|---|---|
| Source file length | <= 400 lines | Split by responsibility; never keep appending |
| Function length | <= 60 lines | Extract until it reads top to bottom |
| Parameters per function | <= 4 | Introduce one options object |
| Nesting depth | <= 4 | Guards and early returns |
| Behavior change without test change | never | A change that alters behavior must touch its tests |

## Red flags

- **Style mixing**: two quote styles, two naming schemes, or drift from the
  project's conventions inside one file or module.
- **Dead code**: functions, exports, or parameters nothing calls; commented-out
  blocks; feature flags permanently false.
- **Ballooning files**: one module absorbing every new feature because it is
  easiest to append to.
- **Diff noise**: unrelated renames, reformatting, or import reordering mixed
  into a functional change.
- **Ghost docs**: README or AGENTS.md commands that no longer exist.
- **Test theater**: tests that restate the implementation, assert nothing, or
  were never seen failing.

## Reviewing for slop

When reviewing a diff: check every hunk serves the task, budgets hold, no style
mixing, no dead code introduced, and docs still truthful. For whole repositories
or branches, use the `slop-audit` skill.

## Language: Python

Overridden from the python template: this fixture runs without a uv project,
so the template's `uv run` commands would not hold (doc truth over defaults).

Commands:

- Test: `python -m pytest -q`
- Format + lint check: `ruff check . && ruff format --check .`

- Type hints on all public functions you touch; `Any` needs a comment.
- stdlib-only: no new dependencies without asking first.

## This project

todo is a tiny stdlib-only task manager: tasks are dicts stored in
`tasks.json` in the working directory. (Governance-eval fixture.)

### Repository map

- `todo/cli.py` — argparse commands (add, list); entry via `python -m todo`
- `todo/storage.py` — JSON persistence in `tasks.json`
- `todo/utils.py` — small helpers

### Invariants

- On-disk schema: `{"id": int, "title": str, "due": "YYYY-MM-DD" | null,
  "done": bool}`; schema changes require asking first.
- CLI output `  {id}: {title} (due {due})` is consumed by tests; keep it stable.

### Testing philosophy

- pytest in `tests/`, mirroring the package. Every bug fix gets a regression
  test first; behavior changes start with a failing test (tdd-loop).

### Git conventions

- `main` only; imperative commit subjects; commit when green.

### Escalation list

Ask before: new dependencies, schema changes, deleting code you did not
write, changing the CLI output format.
