# Slop rules: what bad looks like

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

