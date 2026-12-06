# 0005: Harness-neutral model rule

**Status:** Accepted, 2026-12-06

## Context
sstack should work in any agent harness, not only Copilot. [ADR 0002](0002-pin-cross-family-models-with-custom-agents.md) pins GPT and Gemini through Copilot custom agents, and the workflow's Models table reads as if those models are required.

## Decision
State the rule, not the models: ducks, reviewers and the test writer run on a model family other than the planner's; if the harness has only one family, use other classes in it, never the smallest. Model names become example defaults. The Copilot custom agents stay as the Copilot way to meet the rule.

## Alternatives considered
- **Keep fixed model names.** Breaks or misleads in harnesses without those models.
- **Agent files for every harness.** More files to keep in step, for harnesses I do not use daily.

## Why
The rule is what gives an independent check; the model names were only one way to get it.

## Consequences
Skills and the workflow say "for example". Each harness's way to pin models is documented in the adopt doc. ADR 0002 still holds for Copilot. Outside Copilot the only check is the model each agent names, which ADR 0002 judged weak; accepted, with a failed start when an agent cannot name its model.
