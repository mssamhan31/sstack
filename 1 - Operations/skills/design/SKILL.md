---
name: design
description: Run the whole Design phase to one approval - grilling, intent, spec, plan, ADRs, rubberduck and mockup - then hand off to Build. Use when starting a new feature, change or project, when asked to design, scope or plan a piece of work end to end, or when typing /design.
---

# Design

Take a request from idea to one approval and a Build handoff. You orchestrate; each step uses its own skill.

## Where files go

All files go in `docs/iterations/YYMMDD-<slug>/`, with today's date and a short slug. Create the folder at the start.

## Fast path

If the change fits in one sentence, skip the iteration folder and the steps below. State the goal, the done-when and the check in chat, then build. ADRs still apply if a big decision is made.

## Steps

1. **Grilling.** Interview me in rounds with [grilling](../grilling/SKILL.md). Record each big, non-obvious decision with [adr](../adr/SKILL.md) as it is made. Save the agreed answers to `grilling.md` in the iteration folder, so a new chat can pick up.
2. **Pause.** Tell me to switch to Opus high. Continue when I reply. This is a hand-over, not an approval.
3. **Intent.** Write `intent.md` with [intent](../intent/SKILL.md).
4. **Spec.** Write `spec.md` and `specs/` with [spec](../spec/SKILL.md).
5. **Plan.** Write `plan.md` with [planning](../planning/SKILL.md).
6. **Rubberduck.** Challenge the docs with [rubberduck](../rubberduck/SKILL.md): two cross-family agents report, you fix, at most 3 rounds. Stop early at a clean round. Carry the remaining items, each with your recommendation, into the explainer's priorities slide, so I decide them at the one approval.
7. **Mockup.** Once, after the last duck round, make the explainer deck and, if there is a user interface, the prototype with [mockup](../mockup/SKILL.md).
8. **One approval.** Give me the paths of the explainer deck and the prototype. I approve or send changes. If I send changes, update the affected docs and HTML files, then ask again. Do not start Build without my approval.
9. **Handoff.** Write `handoff.md` with [handoff](../handoff/SKILL.md). It names `/build`.
10. **Status.** Update `docs/status.md`: one line for this iteration, giving the phase and the next step. Create the file if it is missing.
11. **Commit.** On a feature branch (never main), commit the iteration folder, `docs/adr/` and `docs/status.md`, so Build starts from them.

## Rules

- Level-2 skills run inline in this agent. Use parallel subagents only where a step asks for them (rubberduck).
- Task docs keep a main body of 270 words or fewer, with an optional `## Appendix`. Files in `specs/` are exempt.
- No new scope. Anything not agreed in grilling goes to me as a question.
- Do not write code in Design.

## Stop

Stop after the commit. Reply with the iteration folder path, the branch name, the files written, and the next step: start a fresh session on that branch and type `/build`.
