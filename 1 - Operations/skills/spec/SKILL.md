---
name: spec
description: Called by /design. Write spec.md as a short index of at most one screen that links one detail file per area in specs/. Can also be called directly when asked to write or restructure a specification for a piece of work.
---

# Spec

Write `spec.md` and `specs/<area>.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`.

## Inputs

- `intent.md` in the same folder.
- `grilling.md` and any ADRs written during grilling.

## Steps

1. Split the work into areas. One area per file, named `specs/<area>.md` in lower case with hyphens.
2. Write each detail file: the behaviour, rules and edge cases for that area only. Detail files are exempt from the word limit, but keep them plain and short.
3. Write `spec.md` as an index of at most one screen:
   - a table with one row per area: area, what it covers, link to its detail file;
   - the behaviour in one paragraph;
   - rules that apply everywhere.
4. If there is a user interface, say so in `spec.md` and note that [mockup](../mockup/SKILL.md) will make the prototype after the rubberduck rounds.
5. Link ADRs where a spec rule depends on a decision.
6. Add nothing outside `intent.md`. If the spec needs something the intent does not cover, ask me.

## Output: spec.md

```markdown
# Spec: <title>

Short index. Read a detail file only when you work on that part.

| Area | What it covers | Detail |
|---|---|---|
| <area> | <one line> | [specs/<area>.md](specs/<area>.md) |

## Behaviour in one paragraph

## Rules that apply everywhere

## Mockups
<"Prototype to follow" if there is a user interface, otherwise "No user interface">
```

## Stop

Stop when `spec.md` and every linked detail file are saved and each link resolves. Return the paths to the caller.
