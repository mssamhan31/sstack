# Harness

## The model rule ([ADR 0005](../../../adr/0005-harness-neutral-model-rule.md))

- Ducks, reviewers and the test writer run on a model family other than the planner's or builder's.
- If the harness has only one family, use other classes in that family, for example Fable and Sonnet when the planner is Opus. Never the smallest class (for example Haiku) for ducks, review or tests.
- Each agent names its model at the start of its reply. A same-family or same-class model is a failed start; continue with what did start and mark the round as not independent.
- Model names anywhere in sstack are examples, written "for example" or under "Example defaults".

## Files to change

| File | Change |
|---|---|
| `1 - Operations/AI Coding Workflow.md` | Models table titled "Example defaults"; one line stating the rule above; Build step 4 says "two reviewers from other families (Copilot: Astra and Carbon)". |
| `skills/rubberduck/SKILL.md` | "Pick the ducks" leads with the rule, then Copilot and Claude Code as examples, then "other harnesses: any two models that meet the rule". |
| `skills/planning/SKILL.md` | Rule 3 and the plan template's Review line state the rule; Astra and Carbon become the Copilot example. |
| `skills/build/SKILL.md` | Review step and agent list: same pattern. |
| `skills/multi-agent-review/SKILL.md` | Same pattern. |
| `docs/specs/agents.md` (live) | Table titled "Example defaults (Copilot)"; rule added; "Claude Code fallback" section becomes "Other harnesses". |

Copilot agent files in `1 - Operations/agents/` do not change.

## ADOPT.md (repo root)

Written for an AI agent to follow, under one screen. Sections:

1. **What sstack is**: one line, link to the workflow.
2. **Find your harness**: Copilot (VS Code or CLI), Claude Code, or other.
3. **Windows, Copilot or Claude Code**: run `.\install.ps1` from the repo root. It links skills into `~/.agents/skills`, `~/.claude/skills` and `~/.copilot/skills`, the agents into `~/.copilot/agents`, and the instructions into `~/.copilot/instructions/sstack`.
4. **Claude Code instructions**: `install.ps1` does not load instructions into Claude Code. Tell the user to add import lines for `personal.instructions.md` and `coding-standards.instructions.md` to their user `CLAUDE.md`, using Claude Code's `@path` import. Ask before editing their `CLAUDE.md`.
5. **Other harnesses or operating systems**: link or copy each folder in `1 - Operations/skills/` into the harness's skills folder (`~/.agents/skills` is the common one), and add the two instruction files to the harness's global instructions. Ask the user where these live if unsure.
6. **Models**: apply the model rule; name what you will use for ducks and reviewers.
7. **Check**: list the skills you can now see, and confirm `design`, `build` and `grilling` are among them.
8. **Then**: read `1 - Operations/AI Coding Workflow.md`.

Rules for the AI: never overwrite a real folder or file; ask before editing a user's global config; report what was linked.

README gets one line under "Use it": "Using an AI agent? Point it at [ADOPT.md](ADOPT.md)."
