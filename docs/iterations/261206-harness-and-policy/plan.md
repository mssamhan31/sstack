# Plan: harness-and-policy

## Outcome
See [intent.md](intent.md). Docs, config and one HTML deck: fitting checks, no new code, so no TDD. Pushes and opens a PR.

## Lanes
A, B and C in parallel; D last, as it describes their output.

| Lane | Goal | Files owned | Done when | DoD |
|---|---|---|---|---|
| A Harness | Model rule wording; `ADOPT.md`; README line | workflow doc; rubberduck, planning, build, multi-agent-review skills; `ADOPT.md`; `README.md` | [specs/harness.md](specs/harness.md) met; adopt dry run passes | 1, 2 |
| B Standards | Coding standards file | `instructions/coding-standards.instructions.md` | [specs/coding-standards.md](specs/coding-standards.md) met | 3 |
| C Deck | Public AI policy deck | `1 - Operations/personal_policy/` | [specs/policy-deck.md](specs/policy-deck.md) met; deck checks pass | 4, 5 |
| D Docs | Live docs; pre-commit config | `docs/intent.md`, `docs/spec.md`, `docs/specs/`, `docs/status.md`, `.pre-commit-config.yaml` | Live docs match | 6, 7 |

## Checks (proof in the built report)
- Model names: every GPT, Gemini, Astra, Carbon, Sol or Neon hit outside `agents/` is marked as an example.
- Adopt dry run: a fresh subagent reads only `ADOPT.md` and lists the steps for Copilot, Claude Code and another harness.
- Deck: `?check` "no issues"; screenshot of each slide at its last step; banned-name grep empty; each fact traced to a source.
- Links resolve; README word counts within 270.
- gitleaks and the pre-push hook pass.
- Manual, for you: open the deck and read it front to back.

## Review
Two Claude classes other than the builder's (Fable and Sonnet when Opus builds), read-only, at most 3 rounds.

## Appendix

### Assumptions
- gitleaks 8.30.1 is installed.
- `.pre-commit-config.yaml` is missing, so the planning skill's rule adds one running gitleaks and ruff (the repo has one Python script). No pytest hook: the script's test is unchanged.
- The deck reuses the html-deck template's four licensed energy photos; no new photos.
- "git tree" in the pyramid means git worktrees.
- Claude Code loads extra instruction files through `@path` imports in the user's `CLAUDE.md`.

### Risks
- Inlined photo base64 can match the hook's banned words by chance (for example "unsw" in random text). If the hook hits, re-encode or swap that photo; never weaken the hook.
- Background facts age fast; each carries its date.
