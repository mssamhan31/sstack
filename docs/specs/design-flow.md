# Design flow

`/design` runs these steps in order. All files go in `docs/iterations/YYMMDD-<slug>/` of the repo being designed.

## Size

Every iteration is small, medium or big, and the size sets the ceremony: see the table in [ADR 0006](../adr/0006-iteration-size-classes.md). `/samhan-mode` starts an iteration from a size and an intent, checks the branch is not main, writes `Size: <size>` at the top of `grilling.md`, then runs `/design`. With no size given, the agent asks.

## Steps

1. **Grilling** with me, in rounds, up to the size's question limit. Big decisions go to `/adr` as they are made. Save the agreed answers to `grilling.md` in the iteration folder, so a new chat can pick up.
2. **Pause.** Tell me to switch to Opus high. Continue when I reply. This is a hand-over, not an approval.
3. **Intent** with `/intent`.
4. **Spec** with `/spec`.
5. **Plan** with `/planning`.
6. **Rubberduck** with `/rubberduck`, per the size: small skips it, medium has 1 duck for one pass, big has 2 ducks for at most 2 rounds. Ducks follow the model rule ([models-and-agents.md](models-and-agents.md)); planner fixes. Stop early at a clean round. Remaining items go on the explainer's priorities slide.
7. **Mockup** with `/mockup`, once, after the last duck round: the explainer deck and, if there is a user interface, the prototype. Small skips the explainer deck and gets approval from a chat summary of the definition of done and plan.
8. **One approval.** I read the explainer deck (or the small summary) and the prototype. I approve or send changes.
9. **Handoff** with `/handoff`: `handoff.md` names `/build`.
10. **Status.** Update `docs/status.md`: one line, phase and next step.
11. **Commit** the iteration folder, ADRs and status on a feature branch.

## Fast path

If the change fits in one sentence, skip the iteration folder. State the goal, the done-when and the check in chat, then build. ADRs still apply if a big decision is made.
