# Plan: skills uplift

## Outcome
See [intent.md](intent.md). Docs and config only: fitting checks, no tests. This build pushes and opens a PR.

## Lanes
A to D run in parallel; E runs last, as it lists their output.

| Lane | Goal | Files owned | DoD |
|---|---|---|---|
| A Design skills | design, intent, spec, mockup new; plan, rubberduck renamed and rewritten; grilling, handoff edited | those skill folders | 2, 3, 4, 6, 7 |
| B Build skills | build edited; tdd, adr, built-report new; multi-agent-review edited | those skill folders | 8, 9, 10 |
| C html-deck | page limit, general running order, visual per main slide | html-deck/SKILL.md | 5 |
| D Agents and install | five agent files; install.ps1 links Copilot skills and agents, removes stale junctions; tutor copied | agents/, install.ps1, skills/tutor/ | 11 |
| E Docs | personal instructions, workflow doc, both READMEs, sstack live docs | those files, docs/*.md, docs/specs/ | 1, 12 |

## Checks (output in the built report)
- Skill lint: name matches folder, description within 1024 characters, relative links resolve.
- Definition-of-done trace: item, file, evidence.
- Word counts: 270 for READMEs and main docs.
- install.ps1 twice: second run changes nothing, deletes no real folder.
- Pre-push hook and gitleaks pass. No stale names remain. Global Git rule in CLAUDE.md confirmed.

## Review
Fable and Sonnet (Claude Code fallback), no edits, at most 3 rounds.

## Risks
- Copilot model IDs unverified: run each agent once after install.
- tutor duplicates your synced claude.ai tutor in Claude Code.

## Appendix

### Assumptions
- Skills: `1 - Operations/skills/<name>/SKILL.md`. Agents: `1 - Operations/agents/<name>.agent.md`.
- Agent files use best-guess runtime IDs with `model-policy: preferred`, so a wrong ID falls back instead of blocking.
- Main agent is Opus, so the Claude Code reviewers are Fable and Sonnet.
- The global CLAUDE.md Git rule (R2.1) was changed on 2026-12-04, before the build.
- The skill lint is a scratch script, not committed.
- Stale names to search: `planning`, `rubber-duck`, `docs/<task-name>`, `report.md`.
