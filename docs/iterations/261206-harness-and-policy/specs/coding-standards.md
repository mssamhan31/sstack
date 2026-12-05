# Coding standards

New file: `1 - Operations/instructions/coding-standards.instructions.md`.

Frontmatter, same shape as `personal.instructions.md`:

```yaml
---
name: 'Coding standards'
description: 'How I want code structured: modular and easy to debug.'
applyTo: '**'
---
```

Body: a short intro line, then about 10 numbered rules, one or two lines each, each with a short "why":

1. One module per concern; one job per function. Small enough to read in one screen.
2. Logic in pure functions: input in, output out. Reading files, databases and APIs happens at the edges.
3. No hidden global state. Pass what a function needs as arguments.
4. Configuration (paths, dates, thresholds) lives in one config place, not inside logic.
5. Clear names over comments. Comments say why, not what.
6. Fail loudly and early: validate inputs at boundaries and raise errors that say what was expected and what arrived.
7. Log at boundaries (start, end, row counts, key parameters), not inside tight loops.
8. Each module has its own tests; a bug gets a reproducing test before the fix.
9. Keep steps re-runnable: the same input gives the same output, so a step can be rerun on its own while debugging.
10. Prefer the standard library and existing project code before adding a dependency.

Does not repeat `personal.instructions.md` (scope, Git, talk style). Does not cover publishing; that is `repo-standards.md` in `3 - Reference/`.
