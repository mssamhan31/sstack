# Plan: harness-and-policy

## Outcome
See [intent.md](intent.md). Docs and one HTML deck: no code, so no TDD.

## Lanes
A, B, C in parallel; D last. No two lanes share a file.

| Lane | Goal | Files owned | DoD |
|---|---|---|---|
| A Harness | Model rule wording; `ADOPT.md` | workflow doc; rubberduck, planning, build, multi-agent-review skills; `skills/README.md`; `ADOPT.md` | 1, 2 |
| B Standards | Coding standards file | `instructions/coding-standards.instructions.md` | 3 |
| C Deck | Public AI policy deck | `1 - Operations/personal_policy/` | 4, 5 |
| D Docs | Live docs; rename both `agents.md`; README | `docs/intent.md`, `docs/spec.md`, `docs/specs/`, `docs/status.md`, `README.md`, `docs/iterations/261204-skills-uplift/` | 1, 6 |

## Checks (proof in the built report)
- Model names: grep GPT, Gemini, Astra, Carbon, Sol, Neon, Fable, Sonnet, Haiku, Opus in the DoD 1 scope; duck, reviewer and test-writer hits are examples.
- Adopt dry run: a fresh subagent reads only `ADOPT.md`, lists its steps per harness. Pass: matches the appendix list, no guesses.
- `ADOPT.md` names `coding-standards.instructions.md` in all three harness steps.
- Deck: `?check` clean; screenshot per slide; name check; fact trace.
- `git grep -E '[^-]agents\.md' -- docs` finds nothing outside this iteration.
- README has the `ADOPT.md` link and an `## AI use` heading; relative links resolve; README word counts within 270.
- `gitleaks detect` and `sh .githooks/pre-push` pass.

## Stops and review
1. Before any push: stop; I read the deck locally.
2. Then push, open the PR, and review: two reviewers per the model rule (Copilot: Astra and Carbon; Claude Code: Fable and Sonnet), at most 3 rounds.

## Appendix

### Manual, for me
- Add the `@` import line to my `~/.claude/CLAUDE.md`.
- Run `/rubberduck` once in Copilot and once in Claude Code.

### Expected adopt steps
Get the repo; look for clashes and ask; run `install.ps1` (Windows) and report skips; Claude Code: ask, then add the `@` import; other harness: link skills (and agents for Copilot), add the standards file; name duck and reviewer models; list skills; read the workflow.

### Assumptions
- gitleaks 8.30.1 and ruff are installed. Python is untouched, so ruff and pytest are not run.
- No `.pre-commit-config.yaml`: `install.ps1` sets `core.hooksPath`, which `pre-commit install` refuses, and pre-commit is not installed. The pre-push hook and gitleaks run explicitly instead.
- The deck reuses the template's licensed energy photos.

### Risks
- Inlined base64 can match banned words by chance. The name check strips `data:` URIs; if the hook hits, re-encode that photo. Never weaken the hook.
- Background facts age; each carries its date.
