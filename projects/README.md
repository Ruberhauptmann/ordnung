# Project deltas

One `<name>.md` per governed repository. This is the only per-project free
text in the system; everything else composes from `core/` and `templates/`.

A delta file contains:

- Frontmatter: `project:` (must match the filename) and `language:` (a
  `templates/<language>.md` must exist); optional `skills:` (comma-separated)
  declares the project-scope skills `ordnung compose` installs into the
  repo's `.agents/skills/` and `ordnung check` keeps in sync
- What the project is (2-3 lines)
- The exact "## This project" section of its composed `AGENTS.md`, filled in
  from `templates/project.md` (repository map, invariants, testing philosophy,
  git conventions, escalation list)
- Deliberate overrides of core rules, each with a reason
- Which skills are installed at project scope

One override is structural: a delta that **starts with** a `## Language:`
section replaces the language template wholesale (the delta then owns
everything after the slop rules). Use it when the template's default commands
would not run in the project, and say why in a line above the section.
`ordnung check` verifies the result: drift, the 150-line context budget,
and required sections.

Because deltas live here, a project's `AGENTS.md` can always be regenerated
from the central source, and hand-edits are detectable. `ordnung init <name>`
scaffolds a new delta with honest placeholders; it refuses to overwrite an
existing one.

## Findings from real onboarding

- **Pre-code repos compose ghost commands.** `ordnung init` keeps the language
  template, whose commands (`uv sync`, ...) do not run until the package
  exists, so the composed file violates doc-truth from day one. The honest fix
  is the structural language override: state the pre-code status and the
  toolchain that will apply (pattern: `phystrack.md`).
- **The 150-line context budget shapes delta authoring.** `ordnung check`
  fails composed files over 150 lines; the filled `saboga-api` delta composes
  to 149. Keep sections telegraphic; the language override doubles as the
  budget valve (the python template's 25 lines became 9 in `phystrack.md`).

