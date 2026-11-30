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

In the Design phase, write the result to `docs/<task-name>/intent.md` with: the outcome in one sentence, an explicit and checkable definition of done, and what is out of scope.

Adapted from Matt Pocock's `grilling` skill; see [THIRD_PARTY_NOTICES.md](../../../THIRD_PARTY_NOTICES.md).
