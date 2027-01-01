# Project deltas

One `<name>.md` per governed repository. This is the only per-project free
text in the system; everything else composes from `core/` and `templates/`.

A delta file contains:

- What the project is (2-3 lines)
- Which template(s) it uses
- The exact "## This project" section of its composed `AGENTS.md`, filled in
  from `templates/project.md` (repository map, invariants, testing philosophy,
  git conventions, escalation list)
- Deliberate overrides of core rules, each with a reason
- Which skills are installed at project scope

Because deltas live here, a project's `AGENTS.md` can always be regenerated
from the central source, and hand-edits are detectable.

