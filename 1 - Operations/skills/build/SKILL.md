---
name: build
description: Build an approved plan.md end to end in autopilot as the orchestrator. A fresh agent writes tests first, other agents build in parallel lanes, the orchestrator commits small and often on a feature branch, opens a PR, gets two cross-family reviewers, then writes a built report. Use in the Build phase after the Design handoff, or when asked to build, implement or execute a plan.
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

## Efficiency rule

Before building any check or feature, ask: does it serve a definition-of-done item, and is the return worth the effort? If not, skip it and say so in the report. Never relax a test the plan or `/tdd` requires.

## Steps

1. **Branch.** Switch to the Design branch named in `handoff.md`, or create a feature branch. Never work on main. Commit any uncommitted Design outputs first: the iteration folder, `docs/adr/` and `docs/status.md`. Confirm the plan's definition of done, lanes, file ownership and dependencies; fix small gaps and log them.
2. **Tests first.** Start a fresh subagent as the test writer (Copilot: the `test-writer` custom agent; Claude Code: see [Agents](#agents)). It writes the failing tests with [/tdd](../tdd/SKILL.md) and writes no product code. Commit the tests. If the change has no code behaviour (docs, config, decks), skip this step and use the fitting checks from the plan instead.
3. **Build lanes.** Start builder subagents, never the test writer. Run independent lanes in parallel, nested where the tool allows it. Deep, chained work stays with you. No two lanes own the same file.
   - Give each builder: the lane goal and done-when line, the files it owns (only those), the tests it must make pass, the fast check to run.
   - Builders do not commit. Require: result; files changed; checks run, with actual output; obstacles.
   - You commit each lane's owned paths, small and often, so lanes never commit each other's files.
4. **Decisions.** A big, non-obvious decision made in autopilot goes to [/adr](../adr/SKILL.md). Small, reversible ones go in the report log only.
5. **Integrate and check.** Join the lanes and settle conflicts. Run the fastest relevant checks while building. Run full suites once at the end, only if the change touches them. The mandatory checks in the plan (for example gitleaks, ruff, pytest) must pass.
6. **Live docs.** Merge the iteration's changes into `docs/intent.md`, `docs/spec.md` and `docs/specs/`. Create them if the repo has none. Commit.
7. **Leak check and push.** Run gitleaks before every push. If gitleaks is not installed, stop before the first push and tell me. Push and open a PR to main.
8. **Review.** Start two reviewers in parallel: `review-astra` and `review-carbon`. Give them intent, spec, plan and the PR diff. They never edit files; they may run checks. For high-risk changes (security, data, publication boundaries, many files), use [/multi-agent-review](../multi-agent-review/SKILL.md) instead.
   - Fix each finding, or reject it with evidence. Commit and push fixes (gitleaks first).
   - At most 3 rounds. Stop early at a clean round.
   - Rerun the affected checks and the plan's mandatory checks after the last fix. Collect proof now: test output, and screenshots of anything with a user interface in the iteration's `assets/`.
9. **Report and finish.** Write the built report with [/built-report](../built-report/SKILL.md), saved in the iteration folder. Update the iteration's line in `docs/status.md`. Commit, run gitleaks, push.

## Agents

- Copilot: use the custom agents `test-writer`, `review-astra` and `review-carbon`. Each names its model at the start of its reply.
- An agent that fails to start, or names a model from your own family, is a failed start. Continue with the agents that did start, or a default subagent, and mark that review as not cross-family.
- Claude Code runs only Claude models: read your own model from the system prompt and use two other Claude classes for review (for example Fable and Sonnet when you are Opus). The test writer uses one Claude class other than yours (Sonnet when you are Opus or Fable; Opus when you are Sonnet). Never Haiku for review or tests.
- Flag every fallback in the built report.

## Status

**Complete** only if every definition-of-done item is met and no blocking defect remains. Otherwise **Incomplete**, with the reason.

## Final reply

270 words or fewer: a short recap, the status, the PR link, and the path to the built report.
