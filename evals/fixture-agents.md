# AGENTS.md: todo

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
- Decisions with a rejected alternative worth naming get an ADR in `docs/adr/`.
  If your change contradicts an accepted ADR, stop and propose superseding it;
  never quietly code around it.

## Code quality, non-negotiable

- No dead code: no commented-out blocks, no unused imports, exports, or
  parameters, nothing "kept for later".
- No speculative generality: no parameters, flags, abstractions, or
  configuration that nothing uses yet.
- Files stay focused. If a file exceeds its budget, propose a split; do not
  keep appending.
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

## Slop budgets

| Thing | Budget | Over budget |
|---|---|---|
| Source file length | <= 400 lines | Split by responsibility |
| Function length | <= 60 lines | Extract until it reads top to bottom |
| Parameters per function | <= 4 | One options object |
| Nesting depth | <= 4 | Guards and early returns |
| Behavior change without test change | never | A behavior change must touch its tests |

## Language section: Python

Commands:

- Test: `python -m pytest -q`
- Format + lint check: `ruff check . && ruff format --check .`

Style:

- Type hints on all public functions you touch; `Any` needs a comment.
- Tests live in `tests/` and mirror the package structure.
- Errors: raise specific exceptions; never a bare `except`; never swallow.
- This project is stdlib-only: no new dependencies without asking first.

## This project

todo is a tiny stdlib-only task manager. Tasks are dicts stored in
`tasks.json` in the working directory.

### Repository map

- `todo/cli.py` — argparse commands (add, list); entry point via `python -m todo`
- `todo/storage.py` — JSON persistence in `tasks.json`
- `todo/utils.py` — small helpers

### Invariants

- The on-disk schema is `{"id": int, "title": str, "due": "YYYY-MM-DD" | null,
  "done": bool}`. Schema changes require asking first.
- CLI output format is `  {id}: {title} (due {due})`; tests depend on it.

### Testing philosophy

- pytest, `tests/` mirrors the package. Every bug fix gets a regression test
  first, and every behavior change starts with a failing test (tdd-loop).

### Git conventions

- `main` only; imperative commit subjects; commit when green.

### Escalation list

Ask before: new dependencies, schema changes, deleting code you did not
write, changes to the CLI output format.

