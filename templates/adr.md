# Template: Architecture Decision Record

Store ADRs in the governed project at `docs/adr/NNNN-short-title.md`,
numbered sequentially from 0001. Keep each under ~30 lines. An ADR records
a decision with a rejected alternative worth naming; obvious defaults do not
get one. Use the adr-write skill to capture decisions while their context is
fresh.

Copy this block for each new ADR:

```markdown
# ADR NNNN: <short title, imperative, e.g. "Use WAL for the storage layer">

- Status: proposed | accepted (YYYY-MM-DD) | superseded by ADR MMMM
- Supersedes: none | ADR MMMM

## Context

<!-- The forces at play: constraints, the options considered, why this needs a
     decision. 3-5 lines. -->

## Decision

<!-- What we chose, in imperative voice, and why the alternatives lost.
     1-3 lines. -->

## Consequences

<!-- What this costs us, what it forbids, what it makes easier. 1-3 lines. -->
```

Rule for agents: if your change contradicts an accepted ADR, stop and propose
superseding it; never quietly code around it.

