---
name: planning
description: Turn an approved intent.md and spec.md into plan.md for a build orchestrator. Use in the Design phase, after the spec is reviewed and before rubber-ducking and handoff.
---

# Planning

Write `docs/<task-name>/plan.md`: the fastest safe route to the definition of done.

## Inputs

- `docs/<task-name>/intent.md`: outcome, definition of done, out of scope.
- `docs/<task-name>/spec.md`: behaviour, and mockups if there is a user interface.

## Rules

1. **TDD for code behaviour.** Every step that changes code behaviour starts with a failing test. Name the test and the definition-of-done item it covers. Docs, decks and config get a fitting check instead (link check, rendered view, source check).
2. **AI review before mine.** A reviewer agent from a different model family reviews the finished build, up to 3 rounds, before I review.
3. **Most efficient route.** Pick the path with the best return for the time.
   - Fastest relevant tests while building.
   - Slow or full suites once at the end, only if the change touches them.
   - No long waits, explorations or checks that would not change a decision.
   - Reuse existing code and patterns before writing new ones.
4. **Parallel lanes for wide work only.** Independent modules, exploration and research become lanes for subagents, each owning its own files. Deep, chained work (debugging, dependent fixes) stays with the orchestrator. No two lanes write the same file.
5. **Dependencies only when real.** A lane waits only if it needs another lane's output.
6. **One orchestrator** integrates lanes, settles conflicts and runs final checks.
7. **No new scope.** Nothing outside intent.md.
8. Write assumptions down in the plan so every agent works from the same ones.

## Output: plan.md

```markdown
# Plan: <task-name>

## Outcome
## Definition of done (from intent.md)
## Out of scope (from intent.md)
## Assumptions

## Lanes
| Lane | Goal | Files owned | Failing test first | Done when | Depends on |
|---|---|---|---|---|---|

## Integration and checks
- Fast checks during build:
- Final checks (only if touched):
- Proof to collect (test output, screenshots):

## Review
- Cross-family reviewer, max 3 rounds (multi-agent-review for high-risk changes). Report is Incomplete if a blocking defect remains.

## Risks
```

If the change fits in one sentence and takes under an hour, say so: it takes the fast path, no plan file. If the task is bigger but one continuous thread, plan a single lane.

Keep the plan's main body within 270 words; put detail in an `## Appendix` at the end.
