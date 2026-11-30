---
title: Claude Code CheatSheet
tags:
  - claude
  - claude-code
  - cheatsheet
  - reference
type: reference
status: active
created: 2026-08-30
updated: 2026-08-30
source: https://code.claude.com/docs/en/
---

# Claude Code CheatSheet

> [!note] Scope
> Claude Code, the terminal CLI. Compiled from the official docs on 30 Aug 2026. Claude Code ships fast — if something here does not work, run `/help` and trust the terminal over this note.

---

## 1. The working loop

The procedure that matters more than any individual command. Four phases, and the discipline is not skipping the first two.

**Explore.** `Shift+Tab` until the status line shows plan mode, or start with `claude --permission-mode plan`. Claude reads and answers but changes nothing. Point it at the specific code: *read src/forecasting and explain how the feature pipeline builds lags*.

**Plan.** Ask for a written implementation plan — what files change, what the flow is, what could go wrong. `Ctrl+G` opens it in an external editor so you can correct it. For anything non-trivial, have it write the plan to a `.md` file so the plan survives a `/clear`.

**Implement.** `Shift+Tab` out of plan mode, or approve the plan. Then hold it to the plan you agreed.

**Verify.** Give Claude something that produces a pass or fail — tests, an exit code, a linter, a diff against expected output. Without a check, *you* are the verification loop. With one, Claude iterates until it passes. `/goal <condition>` makes the check run after every turn.

**Commit.** Only when you ask.

Skip the planning phase only when you could describe the diff in one sentence.

### For a larger feature

Start a session with a minimal prompt: *I want to build X. Interview me in detail.* Let it ask about edge cases and trade-offs, have it write the result to `SPEC.md`, then `/clear` and execute from the spec in a clean context.

---

## 2. Session hygiene

Context is the scarce resource, and quality degrades as it fills. This is the part most people neglect.

| Situation | Do this |
|---|---|
| Moving to an unrelated task | `/clear` — fresh context, nothing carried over |
| Same task, context filling up | `/compact` — summarises and frees space; `/compact focus on the API changes` to steer what survives |
| Want to keep only part of the session | `Esc` `Esc` or `/rewind`, pick a checkpoint, then *Summarise up to here* |
| Quick side question | `/btw <question>` — the answer never enters conversation history |
| Went wrong twice on the same thing | `/clear` and rewrite the prompt with what you learned. Do not correct a third time |
| Want to see where context went | `/context` — coloured grid of what is occupying the window |

**Anti-patterns worth naming.** The kitchen-sink session that drifts across three unrelated tasks. Correcting the same misunderstanding over and over instead of restarting. An over-long `CLAUDE.md` where the important rules drown. Accepting plausible-looking code with no verification. Open-ended *investigate this* prompts that pull hundreds of files into context.

---

## 3. Commands I will actually use

| Command | What it does |
|---|---|
| `/init` | Generate a starter `CLAUDE.md` for the repo, or suggest improvements to an existing one. Reads AGENTS.md and Cursor/Copilot rules too |
| `/clear` | New conversation, empty context. Aliases `/reset`, `/new` |
| `/compact [instructions]` | Summarise the conversation to free context |
| `/context` | Visualise context usage and which memory files loaded |
| `/plan [description]` | Enter plan mode |
| `/rewind` | Roll code and conversation back to a checkpoint. Also `Esc` `Esc` |
| `/memory` | Edit `CLAUDE.md`, `CLAUDE.local.md` and auto-memory files |
| `/permissions` | Allow / ask / deny rules, so routine tools stop prompting |
| `/model` | Switch model |
| `/effort` | `low`, `medium`, `high`, `xhigh`, `max`, `auto` |
| `/code-review [--fix]` | Review the diff or PR for bugs. Alias `/review` |
| `/security-review` | Check the diff for vulnerabilities |
| `/diff` | Interactive viewer for uncommitted changes |
| `/usage` | Token spend. Alias `/cost` |
| `/resume` | Return to an earlier conversation |
| `/add-dir <path>` | Give the session another working directory |
| `/mcp` | Manage MCP server connections |
| `/doctor` | Setup checkup; diagnoses and can fix problems |
| `/export [file]` | Export the conversation as text |
| `/help` | The authoritative list, always current |

### Less common, worth knowing exists

`/agents` and `/plugin` for subagents and plugins. `/batch <instruction>` fans a large change out across isolated worktrees. `/loop`, `/goal`, `/background`, `/fork`, `/branch` for longer-running or parallel work. `/deep-research <question>` for a cited web report. `/simplify`, `/copy`, `/theme`, `/keybindings`, `/status`, `/tasks`, `/debug`, `/bug`.

Commands only work at the start of a message.

---

## 4. Keyboard

| Key | Action |
|---|---|
| `Shift+Tab` | **Cycle permission modes** — normal, plan, auto. The one to memorise |
| `Esc` | Interrupt Claude mid-action; context is preserved so you can redirect |
| `Esc` `Esc` | Rewind menu — restore an earlier conversation or code state |
| `Ctrl+C` | Cancel current operation |
| `Ctrl+D` | Exit (twice to confirm) |
| `Ctrl+J` | Newline without submitting |
| `Ctrl+G` | Open the input in an external editor |
| `Ctrl+R` | Search history |
| `Ctrl+O` | Toggle verbose transcript |
| `Ctrl+T` | Toggle the to-do checklist |
| `Alt+V` | Paste an image (`Ctrl+V` on macOS/Linux) |
| `@` | Reference a file inline |
| Up / Down | Previous / next history item |

Rebind in `<local path removed>` (`/keybindings` opens it). `Ctrl+C` and `Ctrl+D` are fixed.

---

## 5. Starting a session from the terminal

```powershell
claude                              # interactive
claude "explain the lag features"   # interactive, with a first prompt
claude -c                           # continue the most recent conversation
claude --resume                     # pick a past session
claude -p "summarise this repo"     # print the answer and exit, for scripts
claude --permission-mode plan       # start read-only, in plan mode
claude --model opus
claude --add-dir ..\shared-data
claude update
claude doctor
```

Piping works: `type errors.log | claude -p "what is failing here"`. For scripting, `-p "..." --output-format json`.

---

## 6. Memory files — what loads, and in what order

Files load from the filesystem root down to the working directory, and all of them concatenate; nothing overrides anything.

| Scope | Path | Applies to |
|---|---|---|
| Personal | `<local path removed>` | Every project on this machine |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | The repo, shared via git |
| Local | `./CLAUDE.local.md` | The repo, this machine only — gitignore it |
| Path-scoped | `./.claude/rules/*.md` | Loaded only when Claude reads matching files, via `paths:` in the frontmatter |

`@path/to/file` inside a memory file imports it, up to four hops deep. Imports still cost tokens at launch — they buy organisation, not context.

Keep each file under about 200 lines. Ruthlessly prune: a long `CLAUDE.md` buries the rules that matter. Anything that *must* happen every time belongs in a hook, not a polite instruction.

---

## 7. Settings

| File | Scope |
|---|---|
| `<local path removed>` | All my projects, this machine |
| `.claude/settings.json` | The project, committed and shared |
| `.claude/settings.local.json` | The project, my machine only — gitignore it |
| `<local path removed>` | Global config: IDE connection, diff tool |

Higher-specificity files win on conflicting keys. `/config` edits them from inside a session. Common contents: `model`, `permissions.allow` / `deny`, `hooks`, `autoCompactEnabled`, `env`.

---

## 8. One-time setup, per machine and per repo

1. `<local path removed>` — personal preferences, all projects. (See the Configs note.)
2. `/init` in each repo — generates the project `CLAUDE.md`. Then edit it down by hand.
3. `/permissions` — allowlist the commands run constantly, so the prompts stop.
4. Hooks in `.claude/settings.json` — for what must happen every time, such as running the formatter after an edit.
5. `.claude/skills/` and `.claude/agents/` — repeatable workflows and specialised reviewers.

---

## Sources

- Slash commands — https://code.claude.com/docs/en/commands.md
- CLI reference — https://code.claude.com/docs/en/cli-reference.md
- Keybindings — https://code.claude.com/docs/en/keybindings.md
- Memory and CLAUDE.md — https://code.claude.com/docs/en/memory.md
- Best practices — https://code.claude.com/docs/en/best-practices.md
- Settings — https://code.claude.com/docs/en/settings.md
