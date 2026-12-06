# Grilling: iteration size

Size: small. Agreed 2026-12-06, one short round.

## Answers

1. **Playwright and worktrees** join the routine, but only for medium and big changes: Playwright as a review step for anything with a page (HTML decks, UIs), worktrees as an option for parallel lanes in `/build`.
2. **Placement:** same branch (`harness-and-policy`) and PR as `261206-harness-and-policy`, as a second iteration folder.
3. **Sizes:** see the table below. The reviewer is always from a different class than the main agent. The fresh test writer (TDD) and the cross-family rule ([ADR 0005](../../adr/0005-harness-neutral-model-rule.md)) stay for every size. Small skips the explainer deck: I approve from a short chat summary. Effort is a stated default where the harness cannot set it.
4. **`/samhan-mode`:** asks for size and intent if missing, checks I am on a feature branch, records the size at the top of `grilling.md`, then starts `/design` with that size.
5. **Install in Claude Code:** the last Build step, done by following `ADOPT.md`, which also tests it. Ask before editing `~/.claude/CLAUDE.md`. Copilot agent files are not linked for Claude Code.

| Size | Grilling | Rubberduck | Reviewers | Rounds | Effort |
|---|---|---|---|---|---|
| Small | ≤3 questions | skip | 1 | 1, no re-review | medium |
| Medium | ≤6 questions | 1 duck | 1 | 1, no re-review | medium |
| Big | as needed | 2 ducks | 2 | ≤2 | high |

## Found during design

All sstack junctions in `~/.claude/skills`, `~/.copilot/skills`, `~/.copilot/agents` and `~/.copilot/instructions/sstack` point to the old clone path, which no longer exists. So no sstack skill loads today. `install.ps1` replaces a junction whose target differs, so re-running it from the new clone fixes this.
