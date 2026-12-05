# Harness

## The model rule ([ADR 0005](../../../adr/0005-harness-neutral-model-rule.md))

Covers ducks, reviewers and the test writer only. The main chat model ("switch to Opus high") is my own choice and is out of this rule.

- They run on a model family other than the planner's or builder's.
- If the harness has only one family, use other classes in that family, for example Fable and Sonnet when the planner is Opus. Never the smallest class (for example Haiku). This is the **fallback**, and the result says it was used, as `rubberduck` does now.
- Each agent names its model at the start of its reply. A model that breaks the rule (the planner's own class; the planner's family when another family is available; the smallest class) is a **failed start**. Continue with what did start and mark the round **not cross-family**, as the existing skills do.
- If no agent that meets the rule can start, run one default subagent, mark the round not cross-family and say why. Never skip the round.
- If an agent cannot tell its own model, treat it as a failed start. Self-reported names are the only check outside Copilot; this is accepted.
- Model names in these files are examples, written "for example" or under "Example defaults".

## Files to change (lane A)

| File | Change |
|---|---|
| `1 - Operations/AI Coding Workflow.md` | Models table titled "Example defaults"; one line stating the rule; Build step 4 says "two reviewers from other families (Copilot: Astra and Carbon)". |
| `skills/rubberduck/SKILL.md` | "Pick the ducks" leads with the rule, then Copilot and Claude Code as examples, then "other harnesses: any two models that meet the rule". Failed-start wording as above. |
| `skills/planning/SKILL.md` | Rule 3 and the template's Review line state the rule; Astra and Carbon become the Copilot example. |
| `skills/build/SKILL.md` | Review step, test writer and agent list: same pattern. |
| `skills/multi-agent-review/SKILL.md` | Same pattern. |
| `skills/README.md` | Word-neutral edit (file is at 270 words): "Copilot cross-family steps: [agents](../agents/)." |
| `ADOPT.md` (new) | See below. |

Lane D changes the live docs: `docs/specs/agents.md`, `docs/specs/build-flow.md`, `docs/specs/layout-and-install.md`, `docs/spec.md` (link to the renamed file), `docs/intent.md`, `README.md`. Lane D marks the duck, reviewer and test-writer model names in `docs/specs/` as examples. It also renames `docs/iterations/261204-skills-uplift/specs/agents.md` the same way and fixes every reference (that iteration's `spec.md` and `specs/build-flow.md`).

README, under "Use it": "Using an AI agent? Point it at [ADOPT.md](ADOPT.md)." New section before "Licence": `## AI use` with one line: "Written with generative AI tools. I set the direction, reviewed every change and own the content." Copilot agent files do not change.

## ADOPT.md (repo root)

Written for an AI agent to follow, about one screen. Sections:

1. **What sstack is**: one line; link to the workflow.
2. **Get it**: if the repo is not on disk, clone it into a permanent folder (links point into it), and work from its root.
3. **Look before linking**: list any existing entries with sstack's skill names in the skills folders, and `~/.copilot/agents`. `install.ps1` replaces a junction that points elsewhere and skips a real folder. Ask the user before going on if anything exists.
4. **Windows, Copilot or Claude Code**: run `.\install.ps1`. If execution policy blocks it, tell the user and suggest `powershell -ExecutionPolicy Bypass -File .\install.ps1`. Report every "Skipped" line. Copilot then loads `coding-standards.instructions.md` through the `~/.copilot/instructions/sstack` junction. Note it also creates `~/.copilot` folders and turns on the pre-push hook in the clone.
5. **Claude Code instructions**: `install.ps1` does not load instructions into Claude Code. Ask the user, then add to `~/.claude/CLAUDE.md`: `@~/.copilot/instructions/sstack/coding-standards.instructions.md` (the junction path has no spaces). Confirm the path exists first; if not, import the clone path with spaces escaped, or stop and tell the user. Add `personal.instructions.md` the same way only if the user says these are their rules (they are written for sstack's owner).
6. **Other harnesses or operating systems**: link or copy each folder in `1 - Operations/skills/` into the harness's skills folder (`~/.agents/skills` is common), and `1 - Operations/agents/` for Copilot. Add `coding-standards.instructions.md` to the harness's global instructions; a repo path with spaces needs each space escaped (`1\ -\ Operations`). Ask where these live if unsure; if the harness has no skills folder, say so and stop.
7. **Models**: one line per harness. Copilot: the custom agents pin them. Claude Code: subagents get a model per call (for example Fable and Sonnet when you are Opus). Other: name the two models you will use; if you cannot choose a subagent model, say the rule cannot be met: rounds then run on one default subagent, marked not cross-family.
8. **Check**: list the skills you can see; `design`, `build` and `grilling` must be there.
9. **Then**: read `1 - Operations/AI Coding Workflow.md`.

Rules: never overwrite a real folder or file; ask before editing a user's global config; report what was linked and skipped.
