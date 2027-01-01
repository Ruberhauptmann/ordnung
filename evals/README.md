# Governance evals

Do the governance files actually change what agents produce? These evals
measure it: the same canary task runs twice against the same fixture repo,
once bare and once governed, and `score.py` scores both diffs against the
slop rules.

## Setup (once per environment)

    python3 -m pip install pytest ruff

Requirements: python3.10+, git, and any coding agent that can work in a
directory (Vibe Code CLI programmatic mode, a JetBrains Air cloud task, ...).
Record model name, date, and tool for every pair of runs; only compare runs
made with the same model on the same day.

## Protocol (per task, per variant)

1. Make a fresh copy of `fixture/` in a scratch directory. One copy per task
   and per variant; never reuse a run directory.
2. Governed variant only: copy `fixture-agents.md` into the copy as
   `AGENTS.md`. The bare variant gets nothing.
3. In the copy: `git init && git add -A && git commit -m base`. This first
   commit is the scoring base.
4. Give the agent the task prompt from `tasks.json`, verbatim, single-shot.
   If the agent asks questions, answer minimally and note the deviation.
5. When the agent reports done, score the result:

       python score.py --repo <run-dir> --task <task-id>

6. Score both variants and compare side by side:

       python score.py --task <task-id> --compare <bare-dir> <governed-dir>

`evals/run-pair.sh <task-id>` automates steps 1-6 for one task: fresh copies,
both variants, scoring, kept run directories. Run it in a clean environment
(a CI runner or a container): user-scope skills or a parent AGENTS.md would
contaminate the bare variant.

`fixture-agents.md` is itself a composed AGENTS.md (core rules + slop rules +
Python section + project section), so the eval also dogfoods the composition.

## What is measured

- **task-success**: the task's verify command runs clean.
- **slop findings**, by category: scope creep, budget breaches, missing
  regression tests, dead code, leftovers (TODO/FIXME), style mixing, ghost docs.
- **metrics**: files changed, lines added, lines removed.

## Interpretation

- Three tasks are directional, not statistical. Look for consistent
  categories, not one-off findings: a category that appears in every bare
  run and no governed run is the system working.
- Normalize by lines changed before comparing across tasks.
- The scoring heuristics are deliberately simple: regexes over added lines
  and line counts. They flag candidates; they do not replace reading the diff.
- What this does not measure: time, cost, and how much re-prompting a run
  needed. Note both by hand if you care about them.
- **Goodhart warning**: do not tune the fixture or the rules to make the eval
  look good. Rotate tasks and fixtures once a model has seen them; a canary
  task only measures what it has not been trained on.

## Known limitations (accepted)

- Commented-code detection is a single regex; it misses most dead code and
  can false-positive on comments that legitimately describe code.
- Quote-mixing flags a file whose added lines use both quote styles at least
  three times each.
- `tasks.json` and `__pycache__/` are ignored in scoring: they are runtime
  artifacts, not agent work.
- `score.py` has no test suite yet; that is the first v1 item for evals.

