# Design flow

`/design` runs these steps in order. All files go in `docs/iterations/YYMMDD-<slug>/` of the repo being designed.

1. **Grilling** with me, in rounds. Big decisions go to `/adr` as they are made. Save the agreed answers to `grilling.md` in the iteration folder, so a new chat can pick up.
2. **Pause.** Tell me to switch to Opus high. Continue when I reply. This is a hand-over, not an approval.
3. **Intent** with `/intent`.
4. **Spec** with `/spec`.
5. **Plan** with `/planning`.
6. **Rubberduck** with `/rubberduck`: two cross-family agents, planner fixes, at most 3 rounds. Stop early at a clean round. Remaining items go on the explainer's priorities slide.
7. **Mockup** with `/mockup`, once, after the last duck round: the explainer deck and, if there is a user interface, the prototype.
8. **One approval.** I read the explainer deck and the prototype. I approve or send changes.
9. **Handoff** with `/handoff`: `handoff.md` names `/build`.
10. **Status.** Update `docs/status.md`: one line, phase and next step.
11. **Commit** the iteration folder, ADRs and status on a feature branch.

## Fast path

If the change fits in one sentence, skip the iteration folder. State the goal, the done-when and the check in chat, then build. ADRs still apply if a big decision is made.
