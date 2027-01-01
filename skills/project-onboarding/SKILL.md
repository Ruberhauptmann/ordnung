---
name: project-onboarding
description: Bring a repository under ordnung governance. Composes its AGENTS.md from core rules, the matching language template, and the project-section template, verifies every documented command runs, and installs the skills.
user-invocable: true
allowed-tools:
  - read_file
  - write_file
  - glob
  - bash
---

# Project onboarding

Wire a project into the ordnung system.

## Procedure

1. Survey the repository: languages, toolchain, real test/lint/type commands,
   layout, and existing conventions worth keeping.
2. Compose the project's root `AGENTS.md`, in this order:
   1. The universal rules from `core/AGENTS.core.md`, verbatim.
   2. The budgets and red flags from `core/slop-rules.md`.
   3. The matching `templates/<language>.md`, with commands adapted to what the
      repository actually uses.
   4. A final "## This project" section composed from `templates/project.md`:
      repository map, invariants, testing philosophy, git conventions, an
      escalation list, plus the design section from `templates/design.md`
      when the project has a user interface, filled with this repository's
      reality.
3. Verify truthfulness: run every command in the composed file. If one fails,
   fix the file, not reality.
4. Copy the relevant skills into the repository's `.agents/skills/` for
   project scope, or keep them user-global in `~/.agents/skills/`.
5. Record the project delta in ordnung's `projects/<name>.md` so it can be
   regenerated and reviewed.
6. Commit `AGENTS.md` together with any correction composing it forced.

