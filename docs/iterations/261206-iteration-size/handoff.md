# Session handoff

## Objective

Build both approved iterations on branch `harness-and-policy` in one `/build` session and one PR: [261206-harness-and-policy](../261206-harness-and-policy/) (big) and this folder (small).

## Status

Design approved 2026-12-06 for both. Nothing built yet.

## Completed

- Big iteration: `intent.md`, `spec.md`, `specs/`, `plan.md`, explainer, three rubberduck rounds; approval note at the end of its `grilling.md`.
- This iteration: `grilling.md`, `intent.md`, `spec.md`, `plan.md`.
- ADRs [0005](../../adr/0005-harness-neutral-model-rule.md) and [0006](../../adr/0006-iteration-size-classes.md).
- `install.ps1` re-run: junctions now target this clone, and `core.hooksPath` is set, so the pre-push hook is live.

## Decisions

- Size table and reviewer rule: [grilling.md](grilling.md), ADR 0006.
- Playwright and worktrees: medium and big only; the deck shows them as current practice.

## Verification

- `sh .githooks/pre-push` passed on the design commits.

## Outstanding

- `phd-deck` is a real folder in `~/.claude/skills` and `~/.agents/skills`, so `install.ps1` skipped it. Report it; do not move it.
- Build stops for my local read of the policy deck before the first push.

## Next action

1. Read the big iteration's `handoff`-level docs (`intent.md`, `spec.md`, `plan.md`), then this folder's. Run lanes A, B, C in parallel, then E (after A, same skills), then D, then F (install, asks me first).

## Suggested skills

- `/build`: a fresh test writer works first with `/tdd` where code behaviour exists; reviewers come from another family and a class other than the main agent's. These docs and decks have no code behaviour, so use the plans' checks.
- `html-deck` for the policy deck.
