# Agents and models

## Default model per phase

| Phase | Model | Effort |
|---|---|---|
| Design, up to the end of grilling | Opus | medium |
| Design, after grilling | Opus | high |
| Rubber ducks | GPT-6.2 Sol and Gemini 4 Neon | high |
| Build, orchestrator and builders | Opus | high |
| Test writer | GPT-6.2 Sol | high |
| Review | GPT-6.2 Astra and Gemini 4 Carbon | high |

I switch the main chat model myself. Subagent models are pinned by agent files.

## Copilot custom agents

Stored in `1 - Operations/agents/` as `<name>.agent.md`. Each sets `model`, `reasoning-effort: high` and `user-invocable: false`. Ducks and reviewers get read-only tools.

| Agent | Model | Tools |
|---|---|---|
| duck-sol | GPT-6.2 Sol | read, search |
| duck-neon | Gemini 4 Neon | read, search |
| review-astra | GPT-6.2 Astra | read, search, execute |
| review-carbon | Gemini 4 Carbon | read, search, execute |
| test-writer | GPT-6.2 Sol | read, search, edit, execute |

Model IDs must match the IDs the Copilot model picker uses. Unverified IDs are listed as a risk in the plan.

## Claude Code fallback

Claude Code runs only Claude models. Skills say: use two Claude classes different from the main agent, for example Fable and Sonnet when the main agent is Opus. Never Haiku for review. The report says the fallback was used.

## Nested and parallel agents

Skills ask for parallel subagents for independent work, and nested subagents where the tool supports it. VS Code's local agent mode needs the `chat.subagents.allowInvocationsFromSubagents` setting. The workflow doc names it. Nothing edits VS Code settings.
