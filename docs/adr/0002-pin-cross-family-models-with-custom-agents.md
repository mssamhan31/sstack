# 0002: Pin cross-family models with Copilot custom agents

**Status:** Accepted, 2026-12-04. Refined by [0005](0005-harness-neutral-model-rule.md): the rule is harness-neutral; these agents are the Copilot way to meet it.

## Context
Rubber ducks, reviewers and the test writer must run on a different model family from the planner and builder. A skill cannot choose a model.

## Decision
Ship Copilot custom agent files with `model`, `model-policy: preferred`, `reasoning-effort: high` and `user-invocable: false`. install.ps1 links them into `~/.copilot/agents`. In Claude Code, fall back to two other Claude classes and say so.

## Alternatives considered
- **Ask in the skill text for "a different model".** Not enforceable; the agent usually reuses its own model.
- **Switch models by hand for each step.** Too much of my attention, and breaks autopilot.

## Why
It is the only documented way to fix a subagent's model and effort in Copilot.

## Consequences
Model IDs must match Copilot's. When models change, I update the agent files.
