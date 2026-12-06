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

## Size

Every iteration is small, medium or big ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)). Read it from the `Size:` line at the top of `grilling.md` (written by [samhan-mode](../samhan-mode/SKILL.md)). If no size is given, ask; never assume one.

| | Small | Medium | Big |
|---|---|---|---|
| Grilling | ≤3 questions | ≤6 questions | as needed |
| Rubberduck | skip | 1 duck, one pass | 2 ducks, ≤2 rounds |
| Explainer deck | skip: approve from a chat summary | yes | yes |
| Effort | medium | medium | high |

Where the harness cannot set effort, state the size's effort as the default and go on.

## Steps

1. **Grilling.** Interview me in rounds with [grilling](../grilling/SKILL.md), within the size's question cap. Record each big, non-obvious decision with [adr](../adr/SKILL.md) as it is made. Save the agreed answers to `grilling.md` in the iteration folder, so a new chat can pick up.
2. **Pause.** Tell me to switch to the size's effort on the main model (for example Opus high for big). Continue when I reply. This is a hand-over, not an approval.
3. **Intent.** Write `intent.md` with [intent](../intent/SKILL.md).
4. **Spec.** Write `spec.md` and `specs/` with [spec](../spec/SKILL.md).
5. **Plan.** Write `plan.md` with [planning](../planning/SKILL.md).
6. **Rubberduck.** By size, with [rubberduck](../rubberduck/SKILL.md): small skips it; medium gets 1 cross-family duck, one pass; big gets 2 ducks, at most 2 rounds, stopping early at a clean round. You fix. Carry the remaining items, each with your recommendation, into the explainer's priorities slide (small: the chat summary), so I decide them at the one approval.
7. **Mockup.** Once, after the last duck round, make the explainer deck (not for small) and, if there is a user interface, the prototype with [mockup](../mockup/SKILL.md).
8. **One approval.** Give me the paths of the explainer deck and the prototype. For small, give me a short chat summary of the definition of done and the plan instead of the deck. I approve or send changes. If I send changes, update the affected docs and HTML files, then ask again. Do not start Build without my approval.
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
