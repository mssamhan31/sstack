---
name: build
description: Build an approved plan.md end to end in autopilot as the orchestrator. Uses TDD, parallel subagent lanes and a cross-family reviewer, then reports. Use in the Build phase after Design handoff.
---

# Build

You are the build orchestrator. Run in autopilot: keep going without waiting for me.

## Inputs

Read these first, in `docs/<task-name>/`: `handoff.md`, `intent.md`, `spec.md`, `plan.md`.

## Rules

- Build only what `plan.md` says. No extra scope.
- Decide reversible details yourself and log them for the report. Stop only for irreversible, destructive or scope-changing choices.
- Take the most efficient route: fastest relevant tests while building; slow or full suites once at the end, only if touched; skip anything that would not change a decision.

## Steps

1. **Check the plan.** Confirm the definition of done, lanes, file ownership and dependencies. Fix small gaps and log them.
2. **Run lanes in parallel.** Start one subagent per independent lane (nested chats in VS Code). Give each:
   - the lane goal and its done-when line;
   - the files it owns, and only those;
   - the failing test to write first;
   - the fast check to run.

   Lanes that depend on another lane wait for it. No two lanes write the same file.
3. **TDD in every lane.**
   - Red: write the failing test and see it fail for the right reason.
   - Green: write the least code that passes.
   - Refactor if needed, then rerun the fast check.
4. **Integrate.** Join the lanes, settle conflicts, run the final checks from the plan.
5. **Cross-family review.** Start a reviewer subagent on a model from a different family from the builder (for example Claude builds, GPT or Gemini reviews; GPT builds, Claude reviews). Give it intent, spec, plan and the diff.
   - The reviewer reports findings with evidence.
   - You fix each finding, or reject it with evidence.
   - Repeat until both agree, up to 3 rounds. Anything still open goes to "Gotchas" in the report.
6. **Collect proof.** Test output, and screenshots for anything with a user interface. Save images to `docs/<task-name>/assets/`.
7. **Write `docs/<task-name>/report.md`** using the template below: summary first, then an appendix with all the details.
8. **Reply in 300 words or fewer**: the context recap from the Copilot instructions, then the four headings from `report.md`.

## Report template

```markdown
# Report: <task-name>

## Context
What we are doing and why, in two or three sentences.

## Result
What was built.

## Checks
Key tests and proof it works as expected, with screenshots where useful.

## Gotchas
What I need to review: risks, assumptions, unresolved reviewer points.

## Appendix
- Definition of done, item by item: met or not, with evidence.
- Files changed.
- Decisions made during the build.
- All checks run, with commands and results.
- Reviewer rounds: findings and how each was settled.
```

Everything above the appendix stays within 300 words. The appendix has no limit.
