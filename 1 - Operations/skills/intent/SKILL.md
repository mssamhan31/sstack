---
name: intent
description: Called by /design. Write intent.md - the outcome in one sentence, a checkable definition of done, and what is out of scope - from the agreed grilling answers. Can also be called directly when asked to write or update an intent, goal or definition of done for a piece of work.
---

# Intent

Write `intent.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`.

## Inputs

- `grilling.md` in the same folder, or the agreed answers in this chat.
- If neither exists, ask me for the outcome and the done-when before writing.

## Steps

1. Write the outcome in one sentence: what changes for the user, not how.
2. Write the definition of done as a numbered list. Each item is checkable: a test, a command, a file that exists, or something I can see. Cut any item that cannot be checked or rewrite it until it can.
3. List what is out of scope, so no agent adds it.
4. Put supporting detail (levels, lists, defaults to confirm) in an optional `## Appendix`.
5. Check the main body is 270 words or fewer. Trim before moving detail to the appendix.
6. Add nothing that was not agreed. If something is unclear, ask me.

## Output: intent.md

```markdown
# Intent: <title>

## Outcome
<one sentence>

## Definition of done
1. <checkable item>

## Out of scope
- <item>

## Appendix
<optional detail>
```

## Stop

Stop when `intent.md` is saved. Return its path to the caller.
