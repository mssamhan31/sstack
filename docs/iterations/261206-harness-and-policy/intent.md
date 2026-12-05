# Intent: harness and policy

## Outcome

sstack works in any agent harness, carries my coding standards, and has a public deck on how I use AI.

## Definition of done

1. The workflow's Models table is titled "Example defaults" and states the model rule ([ADR 0005](../../adr/0005-harness-neutral-model-rule.md)). In the workflow, `skills/`, `docs/specs/`, `README.md` and `ADOPT.md`, every duck, reviewer or test-writer model name is marked as an example.
2. A root `ADOPT.md`, linked from the README, covers Copilot, Claude Code and other harnesses. A fresh subagent given only `ADOPT.md` lists the steps for each, matching the expected list in the plan, and reports no gaps.
3. `1 - Operations/instructions/coding-standards.instructions.md` holds 10 rules for modular, easy-to-debug code, and `ADOPT.md` says how each harness loads it.
4. `1 - Operations/personal_policy/personal_policy.html` is an html-deck: cover, 9 main slides as specified, appendix. `?check` says "no issues"; every slide has been looked at in a screenshot.
5. The deck passes the name check, and every number and quote on slides 1, 4 and 6 traces to a source.
6. Live docs and the README match the change: `docs/specs/agents.md` is renamed `models-and-agents.md` (it was loading as `AGENTS.md` on Windows), and the README gains the ADOPT line and a one-line "AI use" section, within 270 words.
7. gitleaks and `sh .githooks/pre-push` pass. Build stops for my read of the deck before the first push; then a pull request is opened.

## Out of scope

- GitHub Pages, a bash installer, a pre-commit config, testing harnesses other than Copilot and Claude Code.
- Agent files for harnesses other than Copilot; `install.ps1` changes.
- Rewriting the delegation map or templates.
