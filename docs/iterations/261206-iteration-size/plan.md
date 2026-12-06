# Plan: iteration size

Small change. Runs in the same Build session as [261206-harness-and-policy](../261206-harness-and-policy/plan.md), after its lane A, because both touch the same skills.

## Lane E: sizes (DoD 1 to 5)

Files: `1 - Operations/AI Coding Workflow.md`; skills `design`, `grilling`, `rubberduck`, `build`, `multi-agent-review`, `skills/README.md`; new `skills/samhan-mode/SKILL.md`; `ADOPT.md`; `README.md`. ADR 0006 is written in Design.

## Lane C addition (DoD 7)

On the deck's pyramid slide, Playwright and worktrees appear as current practice, marked "medium and big changes".

## Lane F: install (DoD 6), last

1. Re-run `.\install.ps1`; confirm every junction targets this clone.
2. Ask me, then add the `@` import line to `~/.claude/CLAUDE.md`.
3. I start a fresh Claude Code session and check the four skills load.

## Checks

- `git grep -n -i "3 rounds"` in `1 - Operations` finds nothing.
- `git grep -n "samhan-mode"` hits the skill, `skills/README.md`, `ADOPT.md`, README.
- Word counts: `skills/README.md` and README ≤270.
- `Get-ChildItem ~\.claude\skills` shows no target outside this clone.
- gitleaks and `sh .githooks/pre-push` pass.

## Review

Small change: no rubberduck. At Build review, this iteration is covered by the same PR review as the bigger iteration.
