---
name: grilling
description: Stress-test a plan, decision or idea. Use when a request is ambiguous, consequential or has several plausible implementation paths.
---

# Grilling

Build a design tree and interview the user until every consequential branch is settled.

1. Ask facts that can be discovered from the repository or environment only after checking it.
2. Ask the user only about decisions and preferences.
3. Work in rounds. Each round contains the complete frontier of questions that can be answered now.
4. Number every question, explain why it matters and give a recommended answer.
5. Put dependent questions in a later round instead of making the user guess.
6. Recompute the frontier after each answer.
7. Stop when no material decision is silently assumed.
8. Ask for confirmation of the shared understanding before implementation.

Under `/design`, the size caps the questions in total: small ≤3, medium ≤6, big as needed. Ask the ones that matter most. If decisions remain at the cap, write each with your recommended answer as an assumption in `grilling.md` for me to confirm.

Record each big, non-obvious, hard-to-reverse decision with [adr](../adr/SKILL.md) as soon as it is agreed. Small or obvious choices need no ADR.

In the Design phase, save the agreed answers to `grilling.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`, updating it after each round so a new chat can pick up. Then return to the caller. Under `/design`, that is the model-switch pause before [intent](../intent/SKILL.md) writes `intent.md`.

Adapted from Matt Pocock's `grilling` skill; see [THIRD_PARTY_NOTICES.md](../../../THIRD_PARTY_NOTICES.md).
