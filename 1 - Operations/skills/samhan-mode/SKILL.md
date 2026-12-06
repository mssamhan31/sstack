---
name: samhan-mode
description: Start an iteration in samhan mode from a size and an intent, then run /design at that size. Use when typing /samhan-mode, when asked to "start an iteration" or to use samhan mode, or when describing a small, medium or big change to design.
---

# Samhan mode

Start an iteration with its size recorded, so every later step knows how much ceremony to run ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)).

## Steps

1. **Size and intent.** If I did not give a size (small, medium or big) or the intent in a sentence, ask for what is missing. Never assume a size.
2. **Branch.** Check the current branch. If it is main, ask me for a branch name, then create it and switch to it.
3. **Record.** Create the iteration folder `docs/iterations/YYMMDD-<slug>/` and write `Size: <size>` as the first line of its `grilling.md`.
4. **Design.** Run [/design](../design/SKILL.md) at that size, in that folder.
