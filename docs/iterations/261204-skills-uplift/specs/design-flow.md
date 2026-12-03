# Design flow

`/design` runs these steps in order. All files go in `docs/iterations/YYMMDD-<slug>/`.

1. **Grilling** with me, in rounds. Big decisions go to `/adr` as they are made.
2. **Pause.** Tell me to switch to Opus high. Continue when I reply.
3. **Intent** with `/intent`.
4. **Spec** with `/spec`.
5. **Plan** with `/plan`.
6. **Mockup** with `/mockup`: the explainer deck and, if there is a user interface, the prototype.
7. **Rubberduck** with `/rubberduck`: two cross-family agents, planner fixes, at most 3 rounds. The explainer deck is regenerated if the docs changed.
8. **One approval.** I read the explainer deck and the prototype. I approve or send changes.
9. **Handoff** with `/handoff`: `handoff.md` names `/build`.
10. **Status.** Update `docs/status.md`: one line, phase and next step.

## Fast path

If the change fits in one sentence, skip the iteration folder. State the goal, the done-when and the check in chat, then build. ADRs still apply if a big decision is made.
