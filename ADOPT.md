# Adopt sstack

For an AI agent setting up sstack for a user. Follow the steps in order.

Rules: never overwrite a real folder or file; ask before editing a user's global config; report what was linked and skipped.

## 1. What sstack is

A personal workflow for coding with AI agents, packaged as skills, custom agents and instructions. See the [AI Coding Workflow](1%20-%20Operations/AI%20Coding%20Workflow.md).

## 2. Get it

If the repo is not on disk, clone `https://github.com/mssamhan31/sstack.git` into a permanent folder: the links point into it, so moving or deleting it breaks them. Work from its root.

## 3. Look before linking

List any existing entries with sstack's skill names (the folders in `1 - Operations/skills/`) in `~/.agents/skills`, `~/.claude/skills` and `~/.copilot/skills`, plus the retired name `rubber-duck`, and list `~/.copilot/agents` and `~/.copilot/instructions/sstack`. Re-pointing or removing a junction is the only deletion `install.ps1` makes. `install.ps1` replaces a junction that points elsewhere and skips a real folder. If anything exists, show it to the user and ask before going on. The user's yes here covers the links made in steps 4 and 6.

## 4. Windows, Copilot or Claude Code

Run `.\install.ps1` from the repo root. If execution policy blocks it, tell the user and suggest `powershell -ExecutionPolicy Bypass -File .\install.ps1`. Report every "Skipped" line.

It links every folder in `1 - Operations/skills/` into `~/.agents/skills`, `~/.claude/skills` and `~/.copilot/skills`, and `1 - Operations/agents/` into `~/.copilot/agents`. It also creates the `~/.copilot` folders it needs and turns on the pre-push hook in the clone. Copilot then loads `coding-standards.instructions.md` through the `~/.copilot/instructions/sstack` junction.

## 5. Claude Code instructions

`install.ps1` does not load instructions into Claude Code. Ask the user, then add this line to `~/.claude/CLAUDE.md`:

```text
@~/.copilot/instructions/sstack/coding-standards.instructions.md
```

The junction path has no spaces. Confirm it exists first. If it does not, import the clone's `1 - Operations/instructions/coding-standards.instructions.md` with each space escaped (`1\ -\ Operations`), or stop and tell the user. Add `1 - Operations/instructions/personal.instructions.md` the same way only if the user says these are their rules: they are written for sstack's owner.

## 6. Other harnesses or operating systems

Link or copy each folder in `1 - Operations/skills/` into the harness's skills folder (`~/.agents/skills` is common), and `1 - Operations/agents/` for Copilot. Add `1 - Operations/instructions/coding-standards.instructions.md` to the harness's global instructions; a repo path with spaces needs each space escaped (`1\ -\ Operations`). Ask the user where these live if unsure. If the harness has no skills folder, say so and stop. On Linux or macOS, also run `git config core.hooksPath .githooks` in the clone to turn on the pre-push hook.

## 7. Models

Ducks, reviewers and the test writer run on a model family other than the main agent's; with only one family, on other classes, never the smallest ([ADR 0005](docs/adr/0005-harness-neutral-model-rule.md)).

- **Copilot:** the custom agents pin them.
- **Claude Code:** subagents get a model per call (for example Fable and Sonnet when you are Opus).
- **Other:** name the two models you will use. If you cannot choose a subagent model, say the rule cannot be met: rounds then run on one default subagent, marked not cross-family.

## 8. Check

List the skills you can see. `design`, `build`, `grilling` and `samhan-mode` must be there.

## 9. Then

Read [`1 - Operations/AI Coding Workflow.md`](1%20-%20Operations/AI%20Coding%20Workflow.md). Start each iteration with `/samhan-mode`: it asks for the size (small, medium or big) and the intent, then runs `/design`.
