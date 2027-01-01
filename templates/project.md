# Template: the "## This project" section

Every governed project's AGENTS.md ends with a "## This project" section
composed from this template. Fill each subsection with the repository's
reality; verify every command mentioned actually runs. An intentionally empty
subsection is a statement too: say so rather than deleting it silently.

```markdown
## This project

<What the codebase is, 2-3 lines.>

### Repository map

<!-- 5-10 lines: where things live, where to start reading. An index, not an
     encyclopedia: point at modules, do not describe them. -->

### Invariants

<!-- What must never silently change: public API surface, database schema,
     numerical or reproducibility conventions, security boundaries. If a task
     touches these, the agent must ask first. -->

### Testing philosophy

<!-- What kind of tests, where they live, naming, unit vs integration split.
     Concrete beats general: "every bug fix gets a regression test" beats
     "tests are good". State the TDD scope: which changes start with a failing test. -->

### Git conventions

<!-- Branch naming, commit message style, PR or direct-to-main flow, what an
     agent may push on its own. -->

### Design (UI projects only)

<!-- For projects with a user interface: compose this from
     templates/design.md. Token discipline, reuse-first, exemplars,
     states, accessibility floor. -->

### Escalation list

<!-- What the agent must never decide alone: new dependencies, public API
     changes, deleting code it did not write, anything covered by an ADR. -->
```

