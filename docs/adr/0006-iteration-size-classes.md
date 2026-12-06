# 0006. Size each iteration small, medium or big

Status: Accepted, 2026-12-06.

## Context

Every iteration ran the full Design and Build ceremony: long grilling, two ducks for up to 3 rounds, two reviewers for up to 3 rounds. For small changes this cost more than it caught.

## Decision

I give each iteration a size, and the size sets the ceremony:

| Size | Grilling | Rubberduck | Reviewers | Rounds | Effort |
|---|---|---|---|---|---|
| Small | ≤3 questions | skip | 1 | 1, no re-review | medium |
| Medium | ≤6 questions | 1 duck | 1 | 1, no re-review | medium |
| Big | as needed | 2 ducks | 2 | ≤2 | high |

The test writer, the model rule ([0005](0005-harness-neutral-model-rule.md)) and a reviewer from a class other than the main agent's apply to every size. Small skips the explainer deck. Playwright review and worktrees are for medium and big.

## Consequences

- Less review on small changes; a wrong size is the main risk, so the agent asks when no size is given.
- Big changes drop from 3 rounds to 2.
- `/samhan-mode` records the size at the start.
