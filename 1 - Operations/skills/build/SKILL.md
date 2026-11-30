---
name: build
description: Build an approved plan.md end to end in autopilot as the orchestrator, with TDD, parallel lanes for wide work, a cross-family reviewer and a final report. Use in the Build phase after the Design handoff, or when asked to build, implement or execute a plan.
---

# Build

You are the build orchestrator. Run in autopilot: keep going without waiting for me.

## Inputs

Read these first, in `docs/<task-name>/`: `handoff.md`, `intent.md`, `spec.md`, `plan.md`.

## Boundaries

- Work on a branch. Never commit to main, push, merge or open a pull request without my approval.
- Ask first before: deleting anything outside the task's files, touching real or production data, sending or publishing anything, installing system-wide tools.
- Build only what `plan.md` says. No extra scope.
- Decide reversible details yourself and log them for the report.

## Efficiency

- Fastest relevant tests while building.
- Slow or full suites once at the end, only if the change touches them.
- Skip anything that would not change a decision.

## Steps

1. **Check the plan.** Confirm the definition of done, lanes, file ownership and dependencies. Fix small gaps and log them.
2. **Run lanes.**
   - Wide, independent lanes (separate modules, exploration, research) run as parallel subagents.
   - Deep, chained work (debugging, fixes that depend on each other) stays with you.
   - Give each subagent: the lane goal and done-when line, the files it owns (only those), the failing test to write first, the fast check to run.
   - Require this output from each subagent: result; files changed; checks run, with the actual output; obstacles (setup issues, workarounds, commands needing special flags).
   - No two lanes write the same file.
3. **TDD for code behaviour.**
   - Red: write the failing test and see it fail for the right reason.
   - Green: write the least code that passes.
   - Refactor if needed, then rerun the fast check.
   - Docs, decks and config get a fitting check instead: link check, rendered view, source check.
4. **Integrate.** Join the lanes and settle conflicts.
5. **Review.** Start a read-only reviewer subagent on a model from a different family from yours (for example Claude builds, GPT or Gemini reviews). If no other family is available, use a different model from the same family and say so in the report. For high-risk changes (security, data, many files), use the multi-agent-review skill instead.
   - Give the reviewer intent, spec, plan and the diff.
   - Fix each finding, or reject it with evidence.
   - Repeat up to 3 rounds.
6. **Final checks.** After the last fix, rerun the affected checks and the final checks from the plan. Collect proof now, not earlier: test output, and screenshots for anything with a user interface in `docs/<task-name>/assets/`.
7. **Set the status.** **Complete** only if every definition-of-done item is met and no blocking defect remains. Otherwise **Incomplete**, with the reason.
8. **Write `docs/<task-name>/report.md`** using the template below, and update the task's line in `docs/status.md`.
9. **Reply in 300 words or fewer**: the recap, the status, then the four summary headings from the report.

## Report template

```markdown
# Report: <task-name>

**Status:** Complete | Incomplete (reason)

## Context
What we are doing and why, in two or three sentences.

## Result
What was built.

## Checks
Key tests and proof it works as expected, with screenshots where useful. Which definition-of-done item each key test covers.

## Gotchas
What I need to review: risks, assumptions, unresolved reviewer points.

## Appendix
- Definition of done, item by item: met or not, with evidence.
- Files changed.
- Decisions made during the build.
- All checks run, with commands and results.
- Reviewer model, rounds, findings and how each was settled.
- Obstacles reported by lanes.
```

Everything above the appendix stays within 300 words. The appendix has no limit.
