# AGENTS.core: universal working rules

> Composed into every governed project's `AGENTS.md`. Edits happen here, in the
> central repo, never in a project's copy. Projects override only in their
> "## This project" section, with a reason.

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

