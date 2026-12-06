# Intent: iteration size

## Outcome

Every sstack iteration is sized small, medium or big, and the size sets how much grilling, rubberduck and review it gets. `/samhan-mode` starts an iteration from a size and an intent. sstack works in my Claude Code.

## Definition of done

1. The workflow doc has the size table from `grilling.md`; the `design`, `grilling`, `rubberduck`, `build` and `multi-agent-review` skills follow it. Big caps rubberduck and review at 2 rounds; no file still says 3 rounds.
2. The reviewer is always from a class other than the main agent's, in every size.
3. Playwright review of pages and worktrees for parallel lanes are steps for medium and big only.
4. `1 - Operations/skills/samhan-mode/SKILL.md` exists and does what grilling answer 4 says. It is listed in `skills/README.md` (≤270 words) and named in `ADOPT.md` and the README.
5. [ADR 0006](../../adr/0006-iteration-size-classes.md) records the size classes.
6. In Claude Code, `/design`, `/build`, `/grilling` and `/samhan-mode` load, after `install.ps1` is re-run from this clone and the `@` import line is added (with my yes).
7. The policy deck's pyramid shows Playwright and worktrees as current practice for medium and big changes.

## Out of scope

- Per-size changes to `tdd`, `mockup` or `handoff` beyond what the table says.
- Linking Copilot agent files into Claude Code.
- Changing the model rule (ADR 0005).
