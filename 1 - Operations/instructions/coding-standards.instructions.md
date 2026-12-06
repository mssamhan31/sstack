---
name: 'Coding standards'
description: 'How I want code structured: modular and easy to debug.'
applyTo: '**/*.py,**/*.sql,**/*.ps1,**/*.sh,**/*.js,**/*.ts,**/*.ipynb'
---

# Coding standards

Write code that is modular and easy to debug, in any language: Python, SQL, PowerShell, shell, JavaScript, TypeScript and notebooks.

1. One module per concern, and one job per function, small enough to read on one screen. Why: a small piece is easy to read, test and swap.
2. Keep logic in pure functions: input in, output out. Touch files, databases and APIs only at the edges. Why: pure logic can be tested without a live system.
3. No hidden global state. Pass what a function needs as arguments. Why: you can see everything that affects the result.
4. Keep configuration (paths, dates, thresholds) in one config place, not inside logic. Why: one change in one spot, and no buried magic values.
5. Use clear names. Comments say what a block is for and why, not what the syntax does. Why: the next reader, often you, needs the intent.
6. Fail loudly and early: check inputs at boundaries, and make errors say what was expected and what arrived. Why: the error points straight at the cause.
7. Log at boundaries (start, end, row counts, key parameters), not inside tight loops. Why: logs stay short and show where things went wrong.
8. Give each module its own tests, runnable on their own. Why: a failure points to one module.
9. Make steps re-runnable: same input, same output. Why: you can rerun one step alone while debugging.
10. Use the standard library and existing project code before adding a new dependency. Why: fewer moving parts to install, update and debug.
