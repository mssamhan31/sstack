# Spec: iteration size

Index for a small change. The rules of [261206-harness-and-policy/spec.md](../261206-harness-and-policy/spec.md) apply (Australian spelling, no banned names, change only planned files).

## Sizes

The table in [grilling.md](grilling.md) is the source. Wording in the skills:

- **Small:** up to 3 grilling questions; no rubberduck; no explainer deck, approval from a chat summary of the definition of done and plan; 1 reviewer, one pass, findings fixed without re-review; effort medium.
- **Medium:** up to 6 questions; 1 duck, one pass; explainer deck; 1 reviewer, one pass; Playwright and worktrees as needed; effort medium.
- **Big:** questions as needed; 2 ducks and 2 reviewers, at most 2 rounds each; explainer deck; Playwright and worktrees as needed; effort high.
- The fast path (one-sentence change) stays as it is.
- No size given: ask. Never assume one.

## Reviewer and model rule

Ducks, reviewers and the test writer follow ADR 0005. In addition, the reviewer is never the main agent's class.

## `/samhan-mode`

Frontmatter description names "samhan mode", "start an iteration", "small/medium/big change". Steps: ask for missing size or intent; check the branch is not main (create one if needed, ask the name); write `Size: <size>` at the top of `grilling.md`; run `/design` at that size.

## Install

Re-run `install.ps1` from this clone, then follow `ADOPT.md` step 5 for the `@` import line. Report what was linked and skipped.
