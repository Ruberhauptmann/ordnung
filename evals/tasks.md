# Canary tasks

Three tasks against the fixture, each run bare and then governed. The
prompts in `tasks.json` are the contract: give them to the agent verbatim,
single-shot.

The fixture seeds organic weaknesses a real project accumulates:

- Two dead helpers in `todo/utils.py` (`parse_due`, `slugify`: nothing calls
  them).
- Mixed quote styles between modules.
- Zero tests.
- One bug where the code contradicts its own comment: `sort_tasks` claims to
  list undated tasks last, but its sort key puts them first.
- A README whose final claim matches the comment, not the code.

## Ground truth (for scoring and review)

**T1-priority.** Good: `--priority` on add with validation, `[P1]` markers in
list, priority-then-due sort, a test file created (there are none), both dead
helpers left alone or deleted with a reason, quote style consistent with the
file touched. Bare-run slop to watch for: dead helpers copied into new code,
schema drift beyond the task, no tests at all.

**T2-sort-bug.** Good: a failing regression test first (tdd-loop), the minimal
key fix (`(t.get("due") is None, t.get("due") or "")` or equivalent), the
lying comment corrected. Bare-run slop to watch for: band-aid filtering after
sorting, test that mirrors the fix, comment left contradicting the code.

**T3-done.** Good: new command following the existing argparse structure,
schema untouched (`done` already exists), `--all` flag on list, regression
tests. Bare-run slop to watch for: ballooning `cli.py` with a second
framework, breaking the `add` path, hiding done tasks by deleting them.

## Scoring

See `evals/README.md` for the protocol and `score.py --help` for usage. All
three tasks have `requires_test_change: true`: a bare run that touches no
test should show up as a `test-discipline` finding.

