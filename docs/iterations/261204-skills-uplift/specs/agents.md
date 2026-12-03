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
| review-astra | GPT-6.2 Astra | read, search, execute (to run checks; never edits) |
| review-carbon | Gemini 4 Carbon | read, search, execute (to run checks; never edits) |
| test-writer | GPT-6.2 Sol | read, search, edit, execute |

Use the runtime model IDs that the editor suggests when typing `model:`, with `model-policy: preferred` so a wrong ID never blocks autopilot. Each agent starts its reply by naming the model it runs on. After install, I run each agent once to confirm its model.

## Claude Code fallback

Claude Code runs only Claude models, and the same fallback applies if a Copilot agent cannot start. The skill reads its own model from the system prompt and uses two other Claude classes, for example Fable and Sonnet when it is Opus. Never Haiku for review. The report says the fallback was used.

## Nested and parallel agents

Skills ask for parallel subagents for independent work. Level-2 skills run inline in the calling agent. Nesting is optional: it is documented only for VS Code's older local agent mode, through the `chat.subagents.allowInvocationsFromSubagents` setting. The workflow doc names it. Nothing edits VS Code settings.
