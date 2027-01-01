# ordnung

A context system for AI-assisted coding: instruction files and skills that keep
coding agents consistent, so projects don't quietly devolve into slop.

**Slop is quality drift**: code that keeps working while getting worse. Inconsistent
style, dead code, ballooning files, diff noise, documentation that lies. Agents
don't cause it on purpose; they cause it when standards are implicit, duplicated,
and never enforced.

ordnung fixes the root causes:

| Cause of slop | ordnung's answer |
|---|---|
| Standards are implicit, so the agent invents its own | One explicit, versioned source: `core/` |
| Instructions are duplicated per project and drift apart | Project `AGENTS.md` files are **composed**, never hand-written |
| Prose is never enforced, so rules rot | Hooks and CI (planned) turn the rules into gates |
| Decay is invisible until it's bad | `slop-audit` skill and budgets make drift measurable |

## What's in here

```
core/AGENTS.core.md      universal working rules, injected into every project
core/slop-rules.md       the anti-slop contract: budgets, red flags, definition of done
templates/*.md           language sections (Python, Rust, TypeScript), the ADR,
                         project-section, and design-section templates
skills/*/SKILL.md        portable skills (agentskills.io): slop-audit,
                         project-onboarding, self-review, debug-loop, adr-write,
                         tdd-loop, design-review
projects/                per-project deltas: the "## This project" free text
src/ordnung/             the CLI: `ordnung compose` and `ordnung check`
tests/                   the CLI's test suite (pytest)
evals/                   governance evals: fixture repo, canary tasks, scoring
scripts/                 maintenance scripts (skill sync)
.github/workflows/       doctor self-check and scheduled governance evals
AGENTS.md                this repo, governed by its own system (dogfooded)
```

## The three layers

1. **Context** (v0, this repo): `AGENTS.md` + skills tell the agent what good
   looks like *before* it starts. Works with every tool that reads `AGENTS.md`:
   Mistral Vibe Code, JetBrains Air, Codex, Cursor, and the rest of the standard's
   adopters.
2. **In-session gates** (planned): Vibe Code `hooks.toml` denies dangerous or
   banned actions live, so the agent self-corrects inside the session.
3. **Post-hoc gates** (planned): CI runs the checks for tools that run no hooks
   (e.g. JetBrains Air cloud tasks), and audits the governance files themselves.

## Usage

Point any project at this system:

1. Brand-new project: `ordnung init <name> --repo <path>` scaffolds the delta
   (honest placeholders, no invented invariants) and composes immediately;
   fill the placeholders as reality appears, then recompose. Existing
   project: draft the delta (`projects/<name>.md`; the `project-onboarding`
   skill does the surveying), then compose its root `AGENTS.md`:

       ordnung compose --project <name> --repo <path-to-project>

   A delta may start with its own `## Language:` section to override the
   language template when its default commands would not run there. Its
   frontmatter may declare `skills:` (comma-separated); compose installs
   them into the repo's `.agents/skills/`.

   Inside a governed repo, both commands infer the project from the composed
   AGENTS.md title, so re-composing and checking are zero-argument:

       ordnung compose        # recompose the repo you are in
       ordnung check          # drift gate, budget, and skills sync
2. Keep skills portable: copy or symlink them into a project's
   `.agents/skills/` (project scope) or `~/.agents/skills/` (user scope). Vibe
   Code discovers both; they also work with other agentskills.io-compatible agents.
3. Record the project's specifics in `projects/<name>.md` so the delta is
   reviewable next to the code.
4. Capture decisions with a rejected alternative as ADRs in the project's
   `docs/adr/`, using `templates/adr.md` and the adr-write skill.

## Status

v1. The context layer (instruction files, templates, seven skills) plus
governance evals (fixture repo, canary tasks, scoring script) plus CI (weekly
doctor self-check, scheduled eval runs) plus the `ordnung` CLI:
`compose` regenerates a project's AGENTS.md from core + templates + delta,
`check` is the drift gate (hand-edit detection, 150-line context budget,
required sections). The eval fixture's own AGENTS.md is composed by the CLI,
never hand-written.

Roadmap:
- Vibe Code hooks (`hooks.toml`): bash guard, post-edit slop check
- CI workflow template for projects (GitHub Actions)
- `ordnung check --repo`: verify a governed repo's documented commands run

## License

MIT

