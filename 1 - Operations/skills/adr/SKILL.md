---
name: adr
description: Called by /grilling, /design and /build. Record one big, non-obvious, hard-to-reverse decision as an architecture decision record in docs/adr/NNNN-title.md, with context, decision, alternatives considered, why and consequences. Skip small, reversible decisions. Can also be called directly when asked to write, record or supersede an ADR or a decision record.
---

# ADR

One file per decision, short and plain.

## When to write one

Write an ADR only when the decision is all of:

- big or high-impact (shapes structure, data, tools or workflow);
- non-obvious (a reader would ask "why this?");
- hard to reverse.

Skip small, reversible choices. Log those in the report or the plan instead.

## Steps

1. List `docs/adr/`. Create it if missing. Take the next number, four digits (`0001`, `0002`, ...).
2. Name the file `docs/adr/NNNN-title.md`, with a short kebab-case title (for example `0005-store-forecasts-as-delta.md`).
3. Write it with the template below. Keep it under a screen.
4. **Superseding:** set the old ADR's status to `Superseded by NNNN` and link the new one. In the new one, say which ADR it replaces in Context. Never delete an old ADR.
5. Link the new ADR from wherever the decision is used (plan, spec or report).

## Template

```markdown
# NNNN: <Decision title>

**Status:** Proposed | Accepted | Superseded by NNNN, YYYY-MM-DD

## Context
The problem and the forces at play, in two to four sentences.

## Decision
What we will do, in one or two sentences.

## Alternatives considered
- **<Option>.** Why not.
- **<Option>.** Why not.

## Why
The deciding reason.

## Consequences
What gets easier, what gets harder, and what must be kept up.
```
