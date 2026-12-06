# Coding standards

New file: `1 - Operations/instructions/coding-standards.instructions.md`.

Frontmatter, same shape as `personal.instructions.md`, but applied to code files only so it does not load on docs work:

```yaml
---
name: 'Coding standards'
description: 'How I want code structured: modular and easy to debug.'
applyTo: '**/*.py,**/*.sql,**/*.ps1,**/*.sh,**/*.js,**/*.ts,**/*.ipynb'
---
```

Body: one intro line, then 10 numbered rules, one or two lines each, each with a short "why":

1. One module per concern; one job per function, small enough to read on one screen.
2. Logic in pure functions: input in, output out. Files, databases and APIs are touched at the edges.
3. No hidden global state. Pass what a function needs as arguments.
4. Configuration (paths, dates, thresholds) lives in one config place, not inside logic.
5. Clear names. Comments say what a block is for and why, not what the syntax does.
6. Fail loudly and early: validate inputs at boundaries; errors say what was expected and what arrived.
7. Log at boundaries (start, end, row counts, key parameters), not inside tight loops.
8. Each module has its own tests, runnable on their own.
9. Steps are re-runnable: same input, same output, so one step can be rerun alone while debugging.
10. Standard library and existing project code before a new dependency.

Does not repeat `personal.instructions.md` (scope, Git, talk style, reproducing test per bug). Does not cover publishing; that is `repo-standards.md` in `3 - Reference/`.

When loaded through a Claude Code `@` import the frontmatter shows as text; that is harmless.
