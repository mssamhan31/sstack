# Plan: skills uplift

## Outcome
See [intent.md](intent.md). Docs and config only, no Python. Assumptions are in the appendix.

## Lanes (parallel, no shared files)
| Lane | Goal | Files owned | DoD |
|---|---|---|---|
| A Design skills | design, intent, spec, mockup new; planning→plan, rubber-duck→rubberduck; grilling, handoff edited | those skill folders | 2, 3, 4, 6, 7 |
| B Build skills | build edited; tdd, adr, built-report new; multi-agent-review edited | those skill folders | 8, 9, 10 |
| C html-deck | page limit, general running order, visual per main slide | html-deck/SKILL.md | 5 |
| D Agents and install | five agent files; install.ps1 links Copilot skills and agents, removes stale junctions; tutor copied | agents/, install.ps1, skills/tutor/ | 11 |
| E Docs | personal instructions, workflow doc, skills README, repo README | those four files | 1, 12 |

## Checks
- Skill lint: name matches folder, description within 1024 characters, relative links resolve.
- Word counts within 270 for READMEs and iteration docs.
- install.ps1 run twice: second run only says "Already linked".
- Pre-push hook passes. No stale names remain.

## Review
Two read-only reviewers, Fable and Sonnet (Claude Code fallback), at most 3 rounds.

## Risks
- Copilot model IDs are unverified. Check them in the picker after install.
- The tutor link duplicates the synced claude.ai tutor in Claude Code.
- Nested subagents in Copilot are undocumented.

## Appendix

### Assumptions
- Skills: `1 - Operations/skills/<name>/SKILL.md`. Agents: `1 - Operations/agents/<name>.agent.md`.
- Copilot `model` uses the display form, for example `GPT-6.2 Sol (copilot)`, with `model-policy: required`, so a wrong ID fails loudly instead of falling back to the builder's model.
- The main agent is Opus, so Claude Code ducks and reviewers are Fable and Sonnet.
- Mandatory checks: no Python here, so gitleaks is covered by the existing pre-push hook for this repo. Adding gitleaks itself to sstack is out of scope.
- Skill lint is a scratch script, not committed: it would be new scope.
- Search for stale names: `planning`, `rubber-duck`, `docs/<task-name>`, `report.md`.
