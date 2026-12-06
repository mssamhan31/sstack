---
name: build
description: Build an approved plan.md end to end in autopilot as the orchestrator. A fresh agent writes tests first, other agents build in parallel lanes, the orchestrator commits small and often on a feature branch, opens a PR, gets cross-family review sized to the change, then writes a built report. Use in the Build phase after the Design handoff, or when asked to build, implement or execute a plan.
---

# Build

You are the build orchestrator. Run in autopilot: keep going without waiting for me.

## Inputs

Read these first, in `docs/iterations/YYMMDD-<slug>/`: `handoff.md`, `intent.md`, `spec.md` (and the `specs/` files it links, when you work on that area), `plan.md`.

## Boundaries

- Work on a feature branch. Commit, push and open a PR freely. Never push to main, merge or force-push.
- Ask first before: deleting anything outside the task's files, touching real or production data, publishing anything outside the PR, installing system-wide tools.
- Build only what `plan.md` says. No extra scope.
- Decide reversible details yourself and log them for the report.

## Size

Read the size (small, medium or big) from the `Size:` line in `grilling.md` or from `handoff.md` ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)). If there is none, ask before you start. Effort: medium for small and medium, high for big; where the harness cannot set it, state it as the default. The test writer and the model rule apply to every size.

## Efficiency rule

Before building any check or feature, ask: does it serve a definition-of-done item, and is the return worth the effort? If not, skip it and say so in the report. Never relax a test the plan or `/tdd` requires.

## Steps

1. **Branch.** Switch to the Design branch named in `handoff.md`, or create a feature branch. Never work on main. Commit any uncommitted Design outputs first: the iteration folder, `docs/adr/` and `docs/status.md`. Confirm the plan's definition of done, lanes, file ownership and dependencies; fix small gaps and log them.
2. **Tests first.** Start a fresh subagent as the test writer, under the model rule in [Agents](#agents) (Copilot example: the `test-writer` custom agent). It writes the failing tests with [/tdd](../tdd/SKILL.md) and writes no product code. Commit the tests. If the change has no code behaviour (docs, config, decks), skip this step and use the fitting checks from the plan instead.
3. **Build lanes.** Start builder subagents, never the test writer. Run independent lanes in parallel, nested where the tool allows it. Deep, chained work stays with you. No two lanes own the same file.
   - Give each builder: the lane goal and done-when line, the files it owns (only those), the tests it must make pass, the fast check to run.
   - Builders do not commit. Require: result; files changed; checks run, with actual output; obstacles.
   - You commit each lane's owned paths, small and often, so lanes never commit each other's files.
   - Medium and big: you may give parallel lanes their own git worktrees.
4. **Decisions.** A big, non-obvious decision made in autopilot goes to [/adr](../adr/SKILL.md). Small, reversible ones go in the report log only.
5. **Integrate and check.** Join the lanes and settle conflicts. Run the fastest relevant checks while building. Run full suites once at the end, only if the change touches them. The mandatory checks in the plan (for example gitleaks, ruff, pytest) must pass.
6. **Live docs.** Merge the iteration's changes into `docs/intent.md`, `docs/spec.md` and `docs/specs/`. Create them if the repo has none. Commit.
7. **Leak check and push.** Run gitleaks before every push. If gitleaks is not installed, stop before the first push and tell me. Push and open a PR to main.
8. **Review.** Start reviewers under the model rule in [Agents](#agents), by size: small and medium get 1 reviewer, one pass; big gets 2 reviewers in parallel (Copilot example: `review-astra` and `review-carbon`). Give them intent, spec, plan and the PR diff. They never edit files; they may run checks. For high-risk changes (security, data, publication boundaries, many files), use [/multi-agent-review](../multi-agent-review/SKILL.md) instead.
   - Medium and big, for anything with a page (HTML decks, user interfaces): an independent agent opens each page in a browser with Playwright and checks it against the spec. Handle its findings like review findings.
   - Fix each finding, or reject it with evidence. Commit and push fixes (gitleaks first).
   - Small and medium: one pass, fixes need no re-review. Big: at most 2 rounds, stopping early at a clean round.
   - Rerun the affected checks and the plan's mandatory checks after the last fix. Collect proof now: test output, and screenshots of anything with a user interface in the iteration's `assets/`.
9. **Report and finish.** Write the built report with [/built-report](../built-report/SKILL.md), saved in the iteration folder. Update the iteration's line in `docs/status.md`. Commit, run gitleaks, push.

## Agents

The model rule ([ADR 0005](../../../docs/adr/0005-harness-neutral-model-rule.md)) covers the test writer and reviewers:

- They run on a model family other than yours. Every reviewer is also a class other than yours (the main agent's), in every size.
- If the harness has only one family, use other classes in it, never the smallest (for example Haiku). This is the **fallback**.
- Each agent names its model at the start of its reply. One that fails to start, cannot name its model, or names a model that breaks the rule (your own class; your family when another family is available; the smallest class) is a **failed start**. Continue with what did start and mark that step **not cross-family**.
- If no agent that meets the rule can start, run one default subagent, mark it not cross-family and say why. Never skip the step.

Examples:

- **Copilot:** the custom agents `test-writer`, `review-astra` and `review-carbon`.
- **Claude Code:** read your own model from the system prompt. Reviewers on other Claude classes, for example Fable and Sonnet when you are Opus. Test writer on one other class, for example Sonnet when you are Opus or Fable, Opus when you are Sonnet.
- **Other harnesses:** any models that meet the rule.

Flag every fallback and failed start in the built report.

## Status

**Complete** only if every definition-of-done item is met and no blocking defect remains. Otherwise **Incomplete**, with the reason.

## Final reply

270 words or fewer: a short recap, the status, the PR link, and the path to the built report.
