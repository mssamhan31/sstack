---
name: planning
description: Called by /design. Turn intent.md and spec.md into plan.md for a build orchestrator, with lanes, mandatory checks (gitleaks; ruff and pytest in Python repos) and a cross-family review. Can also be called directly when asked to plan the build of a designed piece of work, after the spec and before rubberduck and handoff.
---

# Planning

Write `plan.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`: the fastest safe route to the definition of done.

## Inputs

- `intent.md`: outcome, definition of done, out of scope.
- `spec.md` and the detail files in `specs/`: behaviour.

## Rules

1. **TDD for code behaviour.** Every step that changes code behaviour starts with a failing test, written by a fresh agent with [tdd](../tdd/SKILL.md). Name the test and the definition-of-done item it covers. Docs, decks and config get a fitting check instead (link check, rendered view, source check).
2. **Mandatory checks.**
   - gitleaks in every repo.
   - ruff and pytest when the repo has Python.
   - If the repo has no `.pre-commit-config.yaml`, the plan adds one that runs these checks.
3. **Cross-family review before mine.** Reviewers follow the model rule ([ADR 0005](../../../docs/adr/0005-harness-neutral-model-rule.md)): a model family other than the builder's; if the harness has only one family, other classes in it, never the smallest (for example Haiku). The reviewer is always a class other than the main agent's. By size ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)): small and medium get 1 reviewer, one pass, no re-review; big gets 2 reviewers, at most 2 rounds. Copilot example: `review-astra` and `review-carbon`. Claude Code example: Fable and Sonnet when the builder is Opus. Use [multi-agent-review](../multi-agent-review/SKILL.md) for high-risk changes.
4. **Most efficient route.** Pick the path with the best return for the time.
   - Fastest relevant tests while building.
   - Slow or full suites once at the end, only if the change touches them.
   - No long waits, explorations or checks that would not change a decision.
   - Reuse existing code and patterns before writing new ones.
5. **Parallel lanes for wide work only.** Independent modules, exploration and research become lanes for subagents, each owning its own files. Deep, chained work (debugging, dependent fixes) stays with the orchestrator. No two lanes write the same file.
6. **Dependencies only when real.** A lane waits only if it needs another lane's output.
7. **One orchestrator** integrates lanes, settles conflicts and runs final checks.
8. **No new scope.** Nothing outside intent.md.
9. Write assumptions down in the plan so every agent works from the same ones.

## Output: plan.md

```markdown
# Plan: <slug>

## Outcome
## Definition of done (from intent.md)
## Out of scope (from intent.md)
## Assumptions

## Lanes
| Lane | Goal | Files owned | Failing test first | Done when | Depends on |
|---|---|---|---|---|---|

## Integration and checks
- Mandatory: gitleaks; ruff and pytest if Python; `.pre-commit-config.yaml` added if missing.
- Fast checks during build:
- Final checks (only if touched):
- Proof to collect (test output, screenshots):

## Review
- Size: <small | medium | big>. Reviewers per the model rule (for example Astra and Carbon in Copilot): <1, one pass | 2, max 2 rounds>. Report is Incomplete if a blocking defect remains.

## Risks
```

If the change fits in one sentence, say so: it takes the fast path, no plan file. If the task is bigger but one continuous thread, plan a single lane.

Keep the plan's main body within 270 words; put detail in an `## Appendix` at the end.

## Stop

Stop when `plan.md` is saved. Return its path to the caller.
