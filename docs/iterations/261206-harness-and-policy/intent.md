# Intent: harness and policy

## Outcome

sstack works in any agent harness, carries my coding standards, and gives the public a clear deck on how I use AI.

## Definition of done

1. The workflow's Models table is titled "Example defaults" and states the model rule ([ADR 0005](../../adr/0005-harness-neutral-model-rule.md)). No skill names a GPT or Gemini model or a Copilot agent without marking it as the Copilot example.
2. A root `ADOPT.md`, linked from the README, tells an AI how to adopt sstack in Copilot, in Claude Code and in any other harness. A fresh subagent given only `ADOPT.md` can list the steps for each harness.
3. `1 - Operations/instructions/coding-standards.instructions.md` holds about 10 rules for modular, easy-to-debug code, and `ADOPT.md` says how each harness loads it.
4. `1 - Operations/personal_policy/personal_policy.html` is an html-deck: cover, 9 main slides in the agreed outline, an appendix. `?check` says "no issues" and every slide has been looked at in a screenshot.
5. The deck names no university, PhD or employer, and every background fact has a source on its sources slide.
6. Live docs (`docs/intent.md`, `docs/specs/`, `docs/status.md`) and the README match the change. Each README stays within 270 words.
7. gitleaks and the pre-push hook pass, and a pull request is open.

## Out of scope

- GitHub Pages, a bash installer, testing harnesses other than Copilot and Claude Code.
- Agent files for harnesses other than Copilot.
- Changes to `install.ps1` behaviour.
- Rewriting the delegation map or declaration templates in `3 - Reference/`.
