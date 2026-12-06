# Models and agents

## The model rule ([ADR 0005](../adr/0005-harness-neutral-model-rule.md))

Ducks, reviewers and the test writer run on a model family other than the planner's or builder's. If the harness has only one family, they use other classes in it, never the smallest; the result says this fallback was used. The reviewer is never the main agent's class, in every size ([ADR 0006](../adr/0006-iteration-size-classes.md)). Model names below are examples.

## Example defaults per phase

| Phase | Model | Effort |
|---|---|---|
| Design, up to the end of grilling | Opus | medium |
| Design, after grilling | Opus | high |
| Rubber ducks | for example GPT-6.2 Sol and Gemini 4 Neon | high |
| Build, orchestrator and builders | Opus | high |
| Test writer | for example GPT-6.2 Sol | high |
| Review | for example GPT-6.2 Astra and Gemini 4 Carbon | high |

Effort for small and medium iterations is medium ([ADR 0006](../adr/0006-iteration-size-classes.md)). I switch the main chat model myself.

## Copilot custom agents (the Copilot example)

In Copilot, custom agents pin the subagent models ([ADR 0002](../adr/0002-pin-cross-family-models-with-custom-agents.md)). Stored in `1 - Operations/agents/` as `<name>.agent.md`. Each sets `model`, `reasoning-effort: high` and `user-invocable: false`. Ducks get read-only tools. Reviewers can also run checks, but never edit.

| Agent | Example model | Tools |
|---|---|---|
| duck-sol | GPT-6.2 Sol | read, search |
| duck-neon | Gemini 4 Neon | read, search |
| review-astra | GPT-6.2 Astra | read, search, execute (to run checks; never edits) |
| review-carbon | Gemini 4 Carbon | read, search, execute (to run checks; never edits) |
| test-writer | GPT-6.2 Sol | read, search, edit, execute |

Use the runtime model IDs that the editor suggests when typing `model:`, with `model-policy: preferred` so a wrong ID never blocks autopilot. Each agent starts its reply by naming the model it runs on. After install, I run each agent once to confirm its model. If an agent names a model that breaks the rule, the caller treats it as a failed start.

## Claude Code and other harnesses

Claude Code runs only Claude models, so it uses the fallback: subagents get a model per call, for example Fable and Sonnet when the main agent is Opus, never the smallest class (for example Haiku). Other harnesses name the two models they will use; see [ADOPT.md](../../ADOPT.md). If an agent fails to start, continue with the agents that did start, or one default subagent, and mark the round not cross-family. Never skip the round.

## Nested and parallel agents

Skills ask for parallel subagents for independent work. Level-2 skills run inline in the calling agent. Nesting is optional: it is documented only for VS Code's older local agent mode, through the `chat.subagents.allowInvocationsFromSubagents` setting. The workflow doc names it. Nothing edits VS Code settings. Worktrees for parallel lanes are for medium and big iterations only.
