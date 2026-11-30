---
title: Claude Code 101
tags:
  - claude
  - claude-code
  - course
  - coding
type: reference
source: https://academy.claude.com/courses/claude-code-101
created: 2026-08-29
updated: 2026-08-29
---

# Claude Code 101

> [!info] Purpose
> Running reference note for the Claude Academy **Claude Code 101** course — merged Q&A answers and lesson summaries, organised by topic. Companion to [Claude 101].

---

## 0. MY WORKING RULES — decided, not optional

> [!important] Default surface: **VS Code extension**
> Decided 2026-08-29. Diffs render in VS Code's native viewer, and my selection and open file become context automatically. Reviewing every diff in the editor is the habit that keeps me in the loop while I'm still learning the tool. Terminal stays open alongside for long runs and anything scripted.

### 1. `/clear` between tasks — one task per session
A session's context is working memory, and it is **cumulative**: every file read, every command output, every correction stays in it. Carrying a finished task's debris into the next one is the single most common reason an agent gets slower, more expensive and dumber over a long sitting.

- **Finished a task? `/clear` before starting the next.** Not `/compact` — that summarises and keeps going; `/clear` wipes and starts fresh. Use `/compact` only when the *same* task has run long.
- `/context` shows what's currently loaded, including which memory files took effect.
- If a task has gone wrong three corrections deep, `/clear` (or rewind) and re-ask beats a fourth correction — the bad turns are still in context, pulling every later answer toward them.
- What survives a `/clear`: nothing from the conversation. What survives `/compact`: the project-root `CLAUDE.md` is re-read from disk and re-injected. **This is why persistent rules belong in CLAUDE.md, not in a chat message.**

### 2. Parallel work → git worktrees, never two sessions on one checkout
```bash
claude --worktree feature-forecast-v2     # terminal 1
claude --worktree fix-data-loader         # terminal 2
```
Each becomes a separate checkout on its own branch under `.claude/worktrees/<name>/`. **File edits are isolated; git history is shared.** Two agents editing the same working directory will overwrite each other's work with no warning — this is the failure mode worktrees exist to prevent.

- The **desktop Code tab does this automatically** for every new session — one reason to use it when juggling three things.
- Add a `.worktreeinclude` file to copy gitignored files (`.env`, local config, credentials) into each new worktree, otherwise the new checkout is missing them.
- Cleanup is prompted on exit interactively; `claude -p` does **not** auto-clean — `git worktree remove` manually.
- Subagents can self-isolate with `isolation: worktree` in their frontmatter.

### 3. CLAUDE.md is the memory — write it down or repeat yourself forever
Every session starts with an empty context window. `CLAUDE.md` is the only thing that reliably carries knowledge across sessions.

**The trigger rule: anything I correct twice goes in the file.** Also when a review catches something Claude should have known, or when a new collaborator would need the same context.

- `/init` generates a first draft from the codebase; refine from there.
- **Under 200 lines.** Longer files consume context *and* reduce adherence — worse on both axes.
- **Specific and verifiable:** "Use 4-space indentation and type hints on public functions", not "write clean code". "Run `pytest -q` before committing", not "test your changes".
- Four scopes, all **concatenated** root-down: managed policy → `<local path removed>` (personal, all projects) → `./CLAUDE.md` (team, committed) → `./CLAUDE.local.md` (personal, gitignored).
- Verify it actually loaded: `/context` → **Memory files**.
- **It is context, not enforcement.** For something that must happen every time — run the linter, block a command — use a **hook**.
- Split large ones into `.claude/rules/` with `paths:` frontmatter so rules load only for matching files.

> [!tip] The three together
> `/clear` keeps each session clean · worktrees keep parallel sessions from colliding · CLAUDE.md is what makes a clean session still know what it needs to. They're one system: **you can afford to clear aggressively precisely because CLAUDE.md remembers for you.**

---

## 1. Course overview

Claude Code is an **agentic coding tool** that lives in the terminal (and IDE, desktop app, and web). It reads the codebase, runs commands, and edits files alongside you — the difference from chat-based assistants is that it *acts* rather than suggests.

Course structure (12 lessons, ~1 hr):
1. **What is Claude Code** — agentic loop, context window, tools, permissions.
2. **Your first prompt** — installation across environments; approval mode, auto-accept, Plan Mode.
3. **Daily workflows** — Explore → Plan → Code → Commit; context management (`/compact`, `/clear`, `/context`); code review.
4. **Customizing** — `CLAUDE.md`, subagents, skills, MCP servers, hooks.

Prerequisites: basic familiarity with an editor and the command line; a Pro, Max or Enterprise account, or an API key.

> [!tip] The framing that matters
> "Getting real value from an agent requires more than installing it and typing a request" — you need to understand how it thinks, what context it has, and how to steer it when it goes wrong. Learn the mechanism first, and the techniques stop feeling like memorised tricks.

## 2. Vocabulary

### Scaffolding
Generating the **standard skeleton** of something new — folders, config files, entry points, test setup, boilerplate — so you start from a working shell instead of a blank page. From building scaffolds: it's the frame you erect before the real work, not the work itself.

Examples: `create-react-app` scaffolds a frontend; `django-admin startproject` scaffolds a web app; asking Claude Code to "scaffold a new service" gets you the directory layout, dependency file, config, and a stub test that runs — all of it obvious, none of it interesting, all of it tedious by hand. Ideal agent work, because correctness is easy to check.

### Working shell
The empty outer structure of a project with nothing inside it yet. **"Working"** = it runs without errors even though it does nothing useful.

> [!warning] Two meanings of "shell"
> Here it means an outer casing (like an eggshell). In `bash`/`device_bash` it means the command-line program. Unrelated words that happen to collide.

### Stub test
A placeholder test that runs and passes but checks almost nothing (`assert True`). Its purpose isn't catching bugs — it proves the test machinery is wired up, so a real test written later will actually execute.

### Bash
The program that reads typed commands and runs them — standard on Linux and Mac (`ls`, `cd`, `grep`, `cat`). Windows uses **PowerShell** and **CMD** instead; bash arrives via WSL or Git Bash. Databricks notebooks accept bash in `%sh` cells.

### `~/`
Shorthand for the home folder. Linux/Mac: `/home/samhan/`. Windows: `<local path removed><me>\`. So `<local path removed>` = `<local path removed><me>\.claude\CLAUDE.md`. A leading dot marks a hidden folder by convention.

### Concatenated
Joined end to end, in order, into one long text. Relevant to CLAUDE.md: a home-folder file and a project file aren't a choice between two — Claude reads **both**, glued together, project one last.

### `.gitignore` / "local gitignored"
`.gitignore` lists paths git should pretend don't exist, so they're never committed or shared. `CLAUDE.local.md` holds personal, project-specific notes — sandbox URLs, test data paths — that teammates shouldn't inherit; you list it in `.gitignore` so it stays on your machine only.

### API
**Application Programming Interface** — a defined way for one program to ask another for something. A menu of requests with agreed inputs and outputs, written for code rather than humans.

### REST / endpoint
**REST** is the dominant convention for web APIs: send an HTTP request to a URL with a verb (`GET` to read, `POST` to create), get structured data back. An **endpoint** is one specific URL on that menu — `https://api.anthropic.com/v1/messages` is the endpoint for "here's a conversation, give me a reply".

### JetBrains
A company that makes IDEs — **PyCharm** (Python), IntelliJ (Java), DataGrip (databases), WebStorm. "The JetBrains extension" = Claude Code running inside PyCharm rather than VS Code.

## 3. Where to run Claude Code

### First principle: the setup is portable
`CLAUDE.md`, skills, settings, permissions and MCP servers load **identically on every surface**, and sessions can be resumed, forked or moved between them. So the choice is mostly **ergonomics, not capability**.

The genuine capability differences are short:
- **Computer Use** and the **iOS Simulator** — desktop app only.
- **Web sessions** — limited MCP support, no plugin installation in-session.
- **Tab completion**, the `!` bash shortcut, `/plugin` and `/resume` — CLI only.
- **JetBrains** — the plugin runs the CLI in the IDE terminal; needs a standalone CLI install.

### The surfaces
| Surface | What it's actually for | Notes |
|---|---|---|
| **Terminal (CLI)** | The full-featured default, and the only place scripting works | All flags; works over SSH to a remote box; diffs render as text |
| **VS Code extension** | A different *review surface*, not a lesser terminal | Diffs in VS Code's native viewer; selection and open file become context automatically; @-mention files with line ranges. Shares `<local path removed>` with the CLI |
| **Desktop Code tab** | Visual session manager | Panes for chat, diff, terminal, file editor. **Every new session automatically gets its own git worktree.** Local / SSH / WSL / cloud selectable per session |
| **Web** (claude.ai/code) | Cloud VM, clones from GitHub | Persists after closing the browser; continue on mobile; pull back down with `claude --teleport <session-id>` |
| **JetBrains** | Same thing inside PyCharm/IntelliJ | Diffs in the IDE viewer; IDE inspection errors exposed to Claude via `getDiagnostics` |

### Headless / scripted use
`claude -p "query"` runs non-interactively and exits — this is what turns Claude Code into a pipeline step.

```bash
git log --oneline | claude -p "summarise these changes"
cat failing_test.log | claude -p --max-turns 5 "diagnose this"
```
Useful flags: `--output-format json`, `--max-turns N`, `--max-budget-usd`, `--permission-mode plan`, `--bare` (faster startup).

### Parallel sessions — worktrees
```bash
claude --worktree feature-auth     # one terminal
claude --worktree bugfix-x         # another
```
Each is a separate checkout on its own branch under `.claude/worktrees/<name>/`. File edits are isolated; git history is shared. The desktop app does this automatically per session. Add a `.worktreeinclude` file to copy gitignored files (`.env` etc.) into each new worktree.

### What experienced users actually do
Less about surface, more about five habits:
1. **Plan mode first** on anything unfamiliar — read the plan before anything is touched.
2. **One task per session**, `/clear` between tasks. A stale context is what makes an agent stupid.
3. **Commit before turning it loose** — the diff is the review, git is the undo.
4. **Maintain CLAUDE.md** rather than repeating yourself. Any correction typed twice belongs in the file.
5. **Parallelise with worktrees**, not by running two sessions on one checkout.

Other documented patterns: *plan locally, execute remotely* (collaborate on the approach in CLI plan mode, push, then hand to a cloud session for autonomous execution); delegate exploration to **subagents** so the main context stays clean; `/context` to see what's loaded, `/compact` when it's bloated.

> [!tip] My setup (Windows, VS Code, Databricks)
> **VS Code extension as the daily driver** — reviewing diffs in the editor is the fastest way to stay in the loop, and that habit matters more than raw speed while learning.
> **Terminal** open alongside for long runs and anything scripted.
> **`claude -p`** the day I want a repeatable batch job — that's the bridge to Databricks work.
> **Cloud/web** for a big refactor to start and check later.
> **Skip JetBrains** unless I move to PyCharm.

> [!warning] Databricks caveat
> Notebooks living in the Databricks workspace are **not local files**, so Claude Code can't touch them. Keep code in a **local git repo** synced through Databricks Git folders / Repos (or an asset bundle), let Claude Code edit there, then push. Same for `.py` job code — repo, not workspace notebook.

Sources: [CLI reference](https://code.claude.com/docs/en/cli-reference), [Worktrees](https://code.claude.com/docs/en/worktrees), [VS Code](https://code.claude.com/docs/en/vs-code), [Desktop](https://code.claude.com/docs/en/desktop), [Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web) — checked 2026-08-29.

## 4. CLAUDE.md — persistent project memory

Every Claude Code session starts with a fresh context window. `CLAUDE.md` is the file you write to carry knowledge across sessions: plain markdown, loaded automatically at the start of every session.

### What goes in it
Whatever you'd otherwise re-explain. Add an entry when:
- Claude makes the same mistake twice.
- A code review catches something Claude should have known about this codebase.
- You type the same correction you typed last session.
- A new teammate would need the same context to be productive.

Content: build and test commands, project layout, conventions, architectural decisions, "always do X" rules.

### Where it lives (load order, broadest → most specific)
| Scope | Location | For |
|---|---|---|
| Managed policy | `<local path removed>` (Windows) | Org-wide standards, set by IT. Cannot be excluded |
| User | `<local path removed>` | Personal preferences across all projects |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared, committed to source control |
| Local | `./CLAUDE.local.md` | Personal, project-specific. Gitignore it |

All discovered files are **concatenated**, not overridden — root-down, so the file closest to where you launched is read last.

### Writing it well
- **`/init`** generates a starting file by analysing the codebase. Refine from there.
- **Under 200 lines.** Longer files consume context and *reduce* adherence.
- **Specific and verifiable:** "Use 2-space indentation", not "format code properly". "Run `npm test` before committing", not "test your changes".
- **Structured** — markdown headers and bullets, not dense paragraphs.
- **Consistent** — contradictory rules mean Claude picks one arbitrarily.
- Import other files with `@path/to/file` (max 4 hops; imports still cost context at launch).
- Verify what actually loaded with **`/context`** → "Memory files".

> [!warning] It's context, not enforcement
> CLAUDE.md is delivered as a message, so Claude tries to follow it but compliance isn't guaranteed. For something that **must** happen — run the linter before every commit, block a command — use a **hook**, which executes deterministically at a lifecycle event.

### CLAUDE.md vs auto memory
| | CLAUDE.md | Auto memory |
|---|---|---|
| Written by | You | Claude |
| Contains | Instructions and rules | Learnings, corrections, preferences |
| Scope | Project, user, or org | Per repository, machine-local |

Auto memory is on by default; browse or edit it with `/memory`. It stores four kinds of note — your role/preferences, feedback and corrections, project context, and reference pointers — and skips anything derivable from the code or already in CLAUDE.md.

### `.claude/rules/` for larger projects
Split instructions into topic files (`testing.md`, `api-design.md`). Add `paths:` frontmatter to scope a rule to matching files, so it only loads when Claude touches them — saves context. For task-specific procedures that don't belong in every session, use a **skill** instead.

### The problem it solves (Lesson 8)
Without a CLAUDE.md, Claude Code **starts fresh every session**: it re-explores the codebase, re-works out the dependencies, re-discovers which features already exist — and fills the gaps with assumptions, which is what makes it hard to steer. CLAUDE.md is the **onboarding script for your codebase**. Its contents are *appended to your prompt* at session start.

### A typical file
```markdown
# Project

This is a Next.js 15 app using the App Router, Tailwind, and Drizzle ORM.

# Commands
- Dev server: `pnpm dev`
- Run tests: `pnpm test`
- Lint: `pnpm lint`

# Code Style
- Use 2-space indentation
- Prefer named exports
- All API routes go in app/api/
- Use server actions instead of API routes where possible
```

Three sections and nothing clever: **stack, commands, conventions**. Ask for a React component after this and it already knows to use Tailwind and follow the house style. Start here, grow it from real friction.

A PySpark/Databricks equivalent would be: the stack (runtime version, key libraries), the commands (how to run tests, how to submit a job), and the conventions (naming for tables, where transformations live, always type-hint public functions, never `collect()` on full data).

### Reference project docs with `@`
```markdown
## README.md

Please read if you need more info: @README.md
```

### Save corrections to memory
Correcting the same thing repeatedly — "always use server actions instead of API routes" — means asking Claude explicitly to **save that rule to memory**. Next session it knows.

> [!tip] Start *without* one — deliberately
> Anthropic's own recommendation: begin a project with **no** CLAUDE.md, and notice where you keep course-correcting. Those corrections *are* the content. This keeps the file compact and earned rather than speculative — a 200-line file of guesses is worse than a 20-line file of real friction. Run `/init` when you're ready to generate one.

> [!important] The recap line
> "The difference between a frustrating Claude Code session and a productive one often comes down to context — and CLAUDE.md is how you provide that context." Start with stack, preferences and commands; build from there.


## 5. The Claude API

A REST API at `api.anthropic.com` giving programmatic access to the models. Key endpoints: **Messages** (conversation), **Message Batches** (async, 50% cheaper), **Token Counting**, **Files**, **Skills**, and beta **Agents** and **Sessions** APIs.

**Billing is per token**, not a subscription: Sonnet 5 ~$2 in / $10 out per million tokens; Opus 5 ~$5 / $25; batch halves it. Prompt caching reduces repeat-context cost.

> [!important] When to use it
> **Subscription = human in the loop. API = code in the loop.**
> If you're the one reading the output, use the app or Claude Code — you've already paid for it. Reach for the API when a *program* calls Claude without you watching.

Useful for me:
- **Batch jobs at scale** — classifying or extracting from thousands of records, where the Batch API's 50% discount and async pattern fit naturally.
- **Inside a Databricks pipeline** — a UDF or job step that calls Claude on each row/partition.
- **Reproducible research** — pinned model version, fixed temperature, logged prompts, so an experiment in a thesis chapter can be re-run and cited.

Concrete examples:
- A **Databricks job** that reads 200,000 network fault descriptions and classifies each into a cause category overnight, via the Batch API at half price.
- A **script** that reads every PDF in a folder and extracts a structured table.
- A **thesis experiment** with a pinned model version and every prompt logged, so a reviewer can reproduce the numbers.
- A small **internal tool** where a colleague types a question and gets an answer without me in the loop.

Not useful for: everyday coding, writing, or analysis — that's what the subscription covers, at a fixed cost and with no code to maintain.

Sources: [How Claude remembers your project](https://code.claude.com/docs/en/memory), [Claude API overview](https://platform.claude.com/docs/en/api/overview), [Claude Code 101](https://academy.claude.com/courses/claude-code-101) — checked 2026-08-29.

## 6. What Claude Code is (Lesson 1)

### The difference from Claude.ai
Claude.ai reads what you paste. Claude Code has **direct access to your files, your terminal, and your whole codebase** — it goes in and does the work instead of handing you code to copy back.

The key differentiator: Claude Code works as an **agent**.

### What an agent is
Software that interacts with its environment and takes actions to complete a defined goal. Mechanically: **a large language model operating in a loop, in real time**, with access to tools, external services, or other agents.

That definition is the whole thing. Not "a smarter chatbot" — a model that can *act*, observe the result, and decide what to do next.

### What it can actually do
- **Read and understand the codebase** — explain a feature, trace a bug across files.
- **Edit files across the project** — refactor a function and update every reference to it.
- **Run terminal commands** — execute the build, run tests, install packages, and use the output to decide the next step.
- **Search the web** — pull current documentation or API references.

### Three things to hold in mind
**The context window is working memory.** It holds a lot, not everything. This is *why* the agentic part matters: rather than loading the whole repo, Claude finds strategic ways to locate the answer inside it — search, read the relevant file, move on.

**It asks permission by default.** Before running commands or making changes. You choose how hands-on to be.

**It makes mistakes.** It can misread intent, introduce a bug, or over-engineer. Staying in the loop is how you catch these early — which is the same discernment habit as §3 of the Claude 101 note.

> [!tip] Available in
> Terminal, VS Code, JetBrains IDEs, the Claude Desktop app, and the web.

## 7. Steering a running agent — queue vs interrupt vs rewind

Four distinct mechanisms. Knowing which one you just used matters.

| Move | Key | What happens |
|---|---|---|
| **Queue** | type + `Enter` while it works | Not an interruption. Claude Code holds the message and passes it to Claude as soon as the current tool calls finish, **within the same turn**. Queued entries are listed above the input box; `Up` from the first line takes them back to edit or drop |
| **Interrupt** | `Esc` | Stops the response or tool call mid-turn so you can redirect. **Work done so far is kept.** Anything queued is sent immediately |
| **Rewind** | `Esc` `Esc` (empty input) | Opens the checkpoint menu to restore code *and* conversation to an earlier point. This is undo, not redirect |
| **Side question** | `/btw` | Asks without touching the main turn. No tool access — answers from context only. Cheap while the prompt cache is warm |
| **Hard stop** | `Ctrl+C` | Interrupts a running operation; with nothing running, first press clears input, second exits |

### Which to use
- **Going the right way, but I remembered something** (a constraint, a file to look at, a preference) → **queue it**. No reason to stop it. This is the common case.
- **It's actively doing the wrong thing**, or about to do something expensive or destructive → **interrupt**.
- **The original request was wrong** → **rewind and re-ask**. Don't pile corrections on top: a conversation full of "no, not like that" pollutes the context and degrades every later turn.
- **I just want to know something** while it works → `/btw`.

> [!warning] The one real hazard — half-finished sweeps
> This applies to *interrupting*, not queuing. If it was renaming a function across eight files and you stop it at three, the codebase is now inconsistent — files already written stay written. After interrupting mid-sweep, either tell it to finish or revert, or rewind. Don't just move on.

> [!tip] Is it safe to type while it's working?
> **Yes.** Queuing never corrupts anything, and it's usually the better move than hitting stop. Same in Cowork: a message sent mid-task steers at the next natural boundary rather than derailing it, and genuinely risky actions stop for approval anyway.

Also runs immediately rather than queueing: `/model`, `/effort`, `/fast` (each changes a setting and applies from the next request in that turn).

Source: [Interactive mode](https://code.claude.com/docs/en/interactive-mode) — checked 2026-08-29.

## 8. The agentic loop, tools & permissions (Lesson 2)

### The loop
1. You enter a prompt.
2. Claude **gathers context** — the model returns either text or a tool call for Claude Code to execute.
3. It **takes action** — edits a file, runs a command.
4. It **verifies the result** against what the prompt asked for.
5. Done → wait for the next prompt. Not done → **loop back and try again**, until the result is complete and verifiable.

Throughout the loop you can add context, interrupt, or steer (see §7).

> [!important] Why this is not a chat window
> Gather → act → **verify** → repeat. The verification step is what makes it an agent: it checks its own work and re-enters the loop when the check fails, rather than handing you an answer and stopping.

### Context
The context window holds the conversation, file contents, command outputs and more. On reaching the limit, Claude Code **compacts** — automatically deciding what to remove or summarise to bring it back to a workable size. (Manual control in §11.)

### Tools
Tools are the backbone of agents. Most assistants take text in and return text out; tools let Claude Code **execute** things — read a file, search the web, run a command — and use the output to decide the next step. It uses semantic understanding to judge when to call a tool and what to do with the result.

### Permission modes
| Mode | Behaviour |
|---|---|
| **Manual** (default) | Asks explicit permission before editing a file or running a shell command |
| **Auto-accept** | Edits files without asking; **commands still require approval** |
| **Plan mode** | Read-only tools only — compiles a plan of action before any work starts |

Cycle modes with `Shift+Tab`. All configurable in the settings file.

> [!warning] On skipping permissions
> Giving Claude Code free rein to run commands means a mistake is harder to catch **before** it happens. The cost of a bad `rm` or a wrong migration is asymmetric — approval friction is cheap insurance.

> [!tip] Sensible default pairing
> **Plan mode** for anything unfamiliar or multi-file — read the plan, then let it run. **Auto-accept** for edits inside a task you've already scoped, since edits are reversible via git and rewind. **Manual** whenever commands touch data, infrastructure, or anything outside the repo.

## 9. Your first prompt — modes in practice (Lesson 4)

You talk to Claude Code as you would any assistant. `Shift+Tab` cycles the modes.

| Mode | Behaviour |
|---|---|
| **Manual** | Asks permission each time it wants to edit a file or run a command |
| **Auto-accept** | File edits approved automatically; **commands still require permission** |
| **Plan** | Read-only tools only — analyses the codebase, researches the implementation, asks clarifying questions, returns a detailed plan it can then execute |

The course's own line: there's no right or wrong answer between manual and auto-accept — it's whatever you're comfortable with.

### Plan Mode is the one that matters
It shines on **multi-step implementations** and on **safe code review**, because read-only means it cannot touch anything while it's working out what to do. The sequence: enter Plan Mode → give the prompt → it explores and asks clarifying questions → review the plan → accept → it executes, asking approval at each step → you can see exactly what it did and how it got there.

### Worked example (course)
Run `claude` in the project root, `Shift+Tab` twice into Plan Mode, then:

> My app needs a dark mode implemented across the entire app. Can you create a toggle switch on the header that allows a user to toggle between light mode and dark mode? I need you to find a good contrast color that works based on my existing light theme.

Note what that prompt does: states the **scope** ("across the entire app"), the **specific artefact** ("toggle switch on the header"), and a **constraint tied to existing state** ("contrast colour that works based on my existing light theme"). That last clause is what stops it inventing a palette.

> [!tip] Recap in one line
> **Be as descriptive as possible, and use Plan Mode to let Claude dig into the details before it writes anything.**

> [!important] How this fits my rules (§0)
> Plan Mode is the cheap insurance: reading a plan costs seconds, unpicking a wrong multi-file edit costs an afternoon. Default to **Plan → review → auto-accept the execution**, since edits are recoverable through git and rewind, while commands are not.

## 10. Explore → Plan → Code → Commit (Lesson 5)

> [!important] The one thing to take from the course
> Without this workflow, most people jump straight to asking Claude to write code — which means more course-correcting later.

| Phase | Purpose |
|---|---|
| **Explore** | Gives Claude the relevant context about the project |
| **Plan** | Creates a plan of action Claude uses to **measure success** against |
| **Code** | The back and forth before settling on the final outcome |
| **Commit** | Review and push, so you can start the next feature |

### Explore & Plan
Fastest route is **Plan Mode** (`Shift+Tab` until "Plan Mode" appears): read-only, so Claude gathers information without touching anything. Example prompt from the course:

> I need to add WebP conversion to our image upload pipeline. Figure out where in the pipeline it should happen, whether we need new dependencies, and how to approach it.

It reads relevant files, runs web searches, returns a plan. Review, and ask it to revise specific areas rather than accepting wholesale.

**This is the best place to course-correct, because it's before any code is written.** You can also run the **Explore subagent** outside Plan Mode when you just want a summary of the codebase with no changes intended.

### Where to do explore & plan — Code, not Chat
Explore means reading **your** files. Chat only sees what you paste, so anything it says about your codebase is inference dressed as fact. The moment the question is "where in *my* pipeline does this go", it must be the tool with file access.

Chat still has an earlier job: the question *before* the codebase question — "is a feature store worth it here", "tradeoffs between these two backtest designs". No repo access needed, cheaper, and you think more freely without an agent itching to act. Settle the shape in Chat, then ground it in Plan Mode.

### Pro tips for Explore & Plan
Roughly in order of value:

1. **Make the plan a file, not a message.** Ask it to write to `docs/plan-<thing>.md`. A plan in the conversation dies at the next `/clear` or compaction; a plan on disk survives, is reviewable in the editor, hand-editable, committable, and can be fed to a **fresh session** for execution. *This is what makes the `/clear`-between-tasks rule practical.*
2. **Demand evidence, not assertions.** Require `file:line` citations for every claim about how the code currently works. Confident invention is the main failure mode of exploring; a pointer makes it verifiable in seconds.
3. **Force the clarifying questions out** before it plans. A plan built on a wrong assumption is worse than no plan, because it looks authoritative.
4. **Ask for 2–3 alternatives with honest tradeoffs**, then pick. One plan invites rubber-stamping.
5. **Write success criteria into the plan** — which tests pass, what the output looks like, what must *not* change. Without it Claude decides for itself when it's done, and it's an optimist.
6. **Read the plan for scope creep.** Agents add error handling, logging and config you didn't ask for. Delete those steps before approving — cheapest possible moment to enforce "nothing outside scope".
7. **Use the Explore subagent for the heavy read.** It burns its own context and returns a summary, keeping the main session clean.

> [!tip] A good explore prompt for my work
> "Trace how the load data flows from ingestion to the feature table and tell me where a new calendar feature should attach. Cite file and line for each claim." Read-only, so it can't break anything while I learn what I've actually got.

### Code
Approve the plan and Claude works the list; choose auto-accept or per-step approval. It troubleshoots before declaring the plan finished, but sometimes you step in. Benefit of having planned: after execution you also hold the context of *how* you got there, which guides the next decisions.

Three things that smooth this phase:
- **Define success criteria** — Claude needs to know what "correct" looks like to be confident in its results.
- **Add tools** — tools remove back-and-forth. Building web UIs? Install Claude in Chrome so Claude Code can drive a browser tab and test the UI directly.
- **Include a test suite** it can validate against continuously. Claude can write the tests, but check they're a reliable source of truth first, or you get false positives.

> [!tip] Recurring problems → CLAUDE.md
> If Claude keeps hitting the same issue, ask it to **save the solution to CLAUDE.md**. That's the trigger rule from §0 in its most literal form.

### Commit
Test the changes yourself, then **run a subagent code reviewer before committing** — a fresh pair of eyes without the main agent's session bias. Then have Claude generate a commit message in your style. Rinse and repeat.

## 11. Context management (Lesson 6)

Context is Claude's **working memory**. Every file read, every command run, every tool result, every message — all of it occupies the window. Finite space, so how you spend it matters.

### Automatic compaction
Approaching the limit, the window is compacted automatically: important details are summarised and unnecessary tool-call results are dropped. **This can lose details** — compaction is lossy, not free.

### The three commands
| Command | Effect | Use when |
|---|---|---|
| `/compact` | Summarises everything up to that point, freeing space while keeping a memory of the work | Mid-feature, hitting the limit, need to continue. Keeps context relevant to the current feature |
| `/clear` | Removes everything. No memory of the previous session | **Starting a new feature.** Stops the previous conversation biasing the new work |
| `/context` | High-level overview: context size, which categories consume most, visual breakdown | Diagnosing why things feel slow or expensive |

> [!important] The rule
> **`/compact` continues a task. `/clear` starts a task.** Anything you want remembered *across* sessions goes in **CLAUDE.md** so Claude never has to rediscover it — that's the whole reason clearing is safe.

### Three ways to save context space
**Be specific.** Counterintuitive but central: a vague prompt *looks* smaller but costs far more. Without clear instructions Claude has to explore the codebase and reason its way to your intent, and that exploration consumes far more space than a detailed prompt ever would. Precision is a context optimisation, not just a quality one.

**Manage MCP servers.** They load **all** their tools into context by default, whether or not you use them. Turn off servers unrelated to the current project. **Skills** are the better pattern — they work similarly but don't load everything upfront, only when relevant.

**Use subagents.** A subagent runs with a **completely separate context window** and returns only a summary. For anything where you just need the answer — "where are the authentication endpoints?" — the search cost lands in the subagent's context, not yours. Delegate the reading, keep the result.

> [!tip] Practical loop
> Run `/context` occasionally to see what's actually eating the window; it's usually MCP tool definitions or a few large file reads. Then: delegate reads to subagents, `/compact` to finish the feature, `/clear` to start the next one.

## 12. Code review & git workflow (Lesson 7)

### Review with a subagent
Before pushing a PR, have a **subagent** review the changes. It runs in its own context window with fresh eyes — it doesn't carry the bias of the main agent that just spent the session writing that code.

Two rules when building a code-reviewer subagent:
- **Restrict it to read-only tools.** A reviewer flags issues; it doesn't edit files. (Otherwise it "fixes" things and you lose the review.)
- **Check the subagent config into the repo**, so the whole team reviews against the same standard.

> [!important] Why the bias point is real
> The agent that wrote the code has every assumption it made still sitting in its context, and will happily re-justify them. A fresh context has only the diff and the codebase — which is exactly what a human reviewer has.

### `/commit-push-pr`
One skill handling commit, push and PR creation in a single step rather than three manual ones. If a **Slack MCP server** is configured with channels listed in `CLAUDE.md`, it posts the PR link to the team channel automatically.

### Resuming a PR — `--from-pr`
When Claude creates a PR via `gh pr create`, the session is **linked to that PR**. To come back later — addressing review comments, fixing a failing build:

```bash
claude --from-pr <PR_NUMBER>
```

Picks up where you left off, with the original session's context.

> [!tip] Why this matters more than it looks
> It's the escape hatch from the `/clear` discipline: normally a finished session's context is gone, but PR-linked sessions can be resumed on demand. So you can clear aggressively between features and still recover the exact thinking behind a PR weeks later.

Small features individually, but together they remove most of the friction between "code works" and "code is merged".

## 13. Subagents (Lesson 9)

### How it works
A lot of the main context gets eaten by exploration — tool calls crawling the codebase, web searches — and most of what that turns up isn't relevant to the feature itself. A subagent handles the task in **its own isolated context window**, runs in parallel, then returns a **summary** to the main agent.

Result: you get the answer without the journey cluttering your context.

### Are they automatic?
**Both — and the distinction matters.**
- **Built-in subagents** (Explore, general-purpose) — Claude spawns these on its own when a task looks like delegation. Nothing to configure.
- **Custom subagents** — also invoked automatically, but the trigger is the agent's **`description` field**. Claude reads available agents' descriptions and picks one when the prompt matches. Can also be called explicitly by name.

> [!important] The description is the most important thing you write
> Phrase it as **when to use this**, not what it is.
> ✗ "Reviews code" → fires never, or constantly.
> ✓ "Use after code changes are complete, before committing, to review a diff for correctness and convention violations."

### Creating one
`/agents` → **Create new agent**. Walks through scope, purpose, tool access, colour. Claude generates the name, description and prompt — a markdown file with YAML frontmatter.

Customisations worth knowing:
- **Persistent memory** — retains memory across conversations. Good for an agent used repeatedly on the same project.
- **Preloaded skills** — add the `skills` key and list skills by name. **Unlike the main conversation, the *entire* skill loads into context here**, so keep preloaded skills small.
- **Check the definition into the repo** so the team uses the same agents.
- **`isolation: worktree`** in frontmatter for any subagent that writes, so it can't collide with the main session.

### Pro tips
1. **Understand the actual trade.** A subagent doesn't save tokens — it spends *more* overall, since it runs its own context doing its own reading. What it buys is a **clean main context**. So delegate read-heavy exploration and review; don't delegate a question answerable in one file read, or you pay a whole extra context for something small.
2. **Restrict tools to the minimum.** A reviewer gets **read-only** tools, full stop — otherwise it "helpfully" fixes what it finds and you lose the review. Least privilege shapes behaviour, not just safety.
3. **The summary is lossy.** You only get what the subagent chose to report. Demand evidence in its prompt — "cite `file:line` for every finding" — or you get confident conclusions you can't check.
4. **Fan out on independent dimensions.** One agent for correctness, one for performance, one for test coverage, in parallel, each unbiased by the others. A single sequential reviewer fixates on whatever it noticed first.
5. **Don't delegate what you need to stay inside.** If the intermediate reasoning is the point — learning the codebase, a decision that hinges on details — do it inline. Delegation is for the conclusion, not the journey.

> [!tip] Recap
> Keeping the main context clean is one of the best ways to stay productive. Run the heavy lifting in the background; bring back only the answer.

Deeper course: [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents).

## 14. Skills (Lesson 10)

A **skill** is a markdown file (`SKILL.md`, or a folder of instructions, scripts and resources) that teaches Claude how to do something once, and Claude applies it automatically whenever it's relevant.

**The `description` is the trigger.** Claude compares your request against every available skill's description and activates the ones that match. Only the **name and description** sit in context; the body loads on demand.

### Where they live
| Location | Scope |
|---|---|
| `<local path removed>` | Personal — follows me across all projects. My commit style, documentation format, how I like code explained |
| `.claude/skills` (repo root) | Project — anyone who clones the repo gets them. Team standards, brand guidelines, house conventions |

### Skills vs CLAUDE.md — the decision
> [!important] One line
> **CLAUDE.md is always loaded. Skills load when they match.** Everything else follows from that.

| | CLAUDE.md | Skill |
|---|---|---|
| Loads | Every conversation | On demand, when the description matches |
| Context cost | Permanent — must stay ~under 200 lines | Name + description only, until used |
| Holds | **Facts and rules** (declarative) | **Procedures** (how to do a task, in order) |
| Example | "Use TypeScript strict mode", "API handlers live in `src/api/handlers/`", build commands | PR review checklist, commit message format, brand guidelines, report template |

**Three questions to decide:**
1. **Every interaction, or one kind of task?** Always → CLAUDE.md. Sometimes → skill.
2. **A fact or a procedure?** Declarative rule → CLAUDE.md. Multi-step "here's how we do X, in this order, with examples" → skill.
3. **Is it long?** Anything with a template, examples, or more than a few steps → skill, because a skill only pays context when used.

The illustrative case: *your PR review checklist has no business being in context while you're debugging.*

### The four mechanisms, ranked by how they fire
| Mechanism | Fires |
|---|---|
| **CLAUDE.md** | Unconditionally, every session |
| **`.claude/rules/` with `paths:`** | Automatically, but only when Claude touches matching files — the middle rung. Good for "in `src/api/**` always validate inputs": a rule, not a procedure, but irrelevant to most of the repo |
| **Skills** | Automatically, on description match |
| **Slash commands** | Only when you type them |

### Applied to my work
- **CLAUDE.md** (Databricks project): runtime version, how to run tests, table naming, "never `collect()` on full data".
- **Skill — forecast evaluation protocol**: horizons, train/test splits, MAPE and pinball loss, baselines, plot conventions. A procedure, long, and irrelevant when fixing a data loader.
- **Skill — CFA L3 answer format**: Schweser/CFAI only, command-word discipline, constructed-response structure.
- **Skill — Obsidian note conventions**: frontmatter, headings, no wikilinks.

All three are **task-shaped, not project-wide facts** — which is exactly why they're skills.

> [!tip] The trigger for writing one
> "If you find yourself explaining the same thing to Claude repeatedly, that's a skill waiting to be written." Same trigger as CLAUDE.md — the difference is only whether it applies always or sometimes.

Deeper course: [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills).

## 15. MCP (Lesson 11)

**Model Context Protocol** — an open standard letting Claude Code connect to external tools and data sources. Claude works out on its own when a query needs them.

Much of the context you need lives *outside* the codebase: databases, productivity apps, public repos. MCP bridges that.

### Connectors vs MCP — the same thing
**Connectors *are* MCP servers**, curated, hosted and one-click in Anthropic's directory. So the question is never "connector or MCP", it's whether the directory already has what you need.

Raw MCP is needed in three cases:
1. Nothing in the directory does the job.
2. The thing runs **locally** — a local database, Zotero's SQLite, your filesystem. Connectors are remote-only; MCP has **stdio** servers for local processes.
3. It's internal/custom and you build it yourself.

### Adding and managing
```bash
claude mcp add ...
```
- **HTTP servers** — remote services hosted by the provider, over the network.
- **Stdio servers** — local processes on your machine.

`/mcp` inside a session shows what's connected, status, and lets you disable servers.

**Scopes:** *local* (this project, just me) · *user* (all my projects) · *project* (`.mcp.json` checked into version control, so the whole team gets identical servers).

### Context cost — the part that matters
> [!warning] MCP servers load **all** their tool definitions into context, used or not
> A pile of configured servers eats the window before you type anything. Run `/mcp` and disable what isn't in play.

Two cheaper alternatives:
- **A CLI equivalent** (`gh`, `aws`, the Databricks CLI) is more context-efficient — no persistent tool definitions.
- **A skill** is cheaper still — only name and description sit in context.

Past **10% of the context window**, Claude Code switches to **tool search mode**, discovering tools on demand. Works, but less reliably.

### Relevant to me (directory, checked 2026-08-29)
| Server | Why |
|---|---|
| **Databricks Genie** | Ask questions against the workspace's trusted data (`genie_ask`, query results) |
| **Context7** | Up-to-date library docs — stops Claude writing PySpark against a version I'm not on |
| **alphaXiv** | Full-text arXiv search and retrieval — direct fit for literature review |
| **Firecrawl** | Papers, GitHub repos, live web research |
| **Notion** | If I use it |

Adopt sparingly, for the context reason above.

## 16. Usage & privacy

### How usage is measured
The underlying unit is **tokens**, and it's a **shared pool** — claude.ai, Claude Code and the desktop app all draw on the same limit.

What burns it faster:
- **Long conversations** — the whole thing is resent as input every turn.
- **Attachments** and large file reads.
- **Higher effort levels** (more thinking tokens) and bigger models.
- **Tools and connectors** — officially described as token-intensive; definitions load whether used or not.
- Code execution with automatic context management on long sessions.

> [!important] Same lesson from three directions
> `/clear` between tasks · disable unused MCP servers · be specific in prompts. These aren't hygiene tips — they *are* the usage budget.

### Privacy
- **Consumer plans (Free, Pro, Max): training on your chats is opt-in**, not automatic. Incognito chats excluded regardless.
- **Deleted chats** leave chat history immediately and backend storage within 30 days.
- **Flagged content** (trust and safety) can be retained up to **2 years**; classifier scores up to 7 years.
- If you opt in to model improvement, data is kept de-identified up to 5 years.
- Anthropic staff don't routinely read conversations; automated classifiers screen content, and humans may review material flagged for policy violations, legal requirements or disputes.

> [!warning] Don't generate passwords with an LLM
> Two reasons, and the first is the real one: **a language model is not a cryptographic random number generator**, so the output is weaker than it looks. Second, the password then exists in chat history, in transit, and in backend storage. Use the browser's generator, Bitwarden, or 1Password.

> [!important] The rule that actually matters for my work
> Don't paste credentials, API keys, or participant/customer data. For industry partner material this matters far more than the password question.

Sources: [How usage and length limits work](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work), [How long do you store personal data](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-personal-data) — checked 2026-08-29.

## 17. Hooks (Lesson 12)

Hooks run commands at specific points in Claude Code's lifecycle. The difference from everything else in this course: **hooks are deterministic — they always run.**

> [!important] The whole lesson in one line
> **If something needs to happen every time without fail, don't put it in a prompt. Put it in a hook.**
> You can tell CLAUDE.md to run Prettier after every edit and *most of the time* it will. A hook makes it happen every single time.

### Use cases
- Auto-formatting after file edits
- Logging every executed command for compliance
- Blocking dangerous operations — writes to production files
- Notifying you when Claude finishes a task

### Events
Configured in `settings.json`: pick an **event**, optionally a **matcher** for which tools it applies to, and a **command**.

| Event | Fires |
|---|---|
| `PreToolUse` | Before a tool call |
| `PostToolUse` | After a tool call completes |
| `UserPromptSubmit` | When you submit a prompt, before Claude processes it |
| `Stop` | When Claude finishes responding |
| `Notification` | When Claude sends a notification |

Many more exist — see the [hooks reference](https://code.claude.com/docs/en/hooks). Configure via the `/hooks` command or by editing `settings.json`.

### The most common hook: auto-format
A `PostToolUse` hook with matcher `"Edit|MultiEdit|Write"` fires whenever Claude modifies a file. The command checks the extension and runs the right formatter — Prettier for TypeScript, `gofmt` for Go, `black`/`ruff` for Python.

### Blocking with `PreToolUse`
The hook receives the tool name and input as **JSON on stdin**. The **exit code** decides what happens:

| Exit code | Behaviour |
|---|---|
| `0` | Proceed normally |
| `2` | **Block the action.** stderr is fed back to Claude as feedback, so it knows *why* and can adjust |
| anything else | Non-blocking error — shown to you, stops nothing |

That exit-2 feedback loop is the elegant part: blocking isn't a dead end, it's a correction Claude can act on.

This is how hard rules get enforced. Block writes to a production config directory. Block bash commands containing `rm -rf`. Block commits to main. **Guaranteed, not suggested.**

### Sharing with a team
Hooks in `.claude/settings.json` are project-level and check into the repo, so everyone gets them automatically. Use the **`CLAUDE_PROJECT_DIR`** environment variable to reference scripts stored in the project, so they resolve regardless of Claude's current working directory.

### Where hooks sit among the four mechanisms
| Mechanism | Guarantee |
|---|---|
| **CLAUDE.md** | Always in context — but *guidance*, not enforcement |
| **Skills** | Load on description match — guidance |
| **Permissions / settings** | Client-enforced allow/deny |
| **Hooks** | **Deterministic — runs regardless of what Claude decides** |

> [!tip] For my work
> A `PreToolUse` block on anything touching production industry partner tables, and a `PostToolUse` `ruff format` on every Python edit, would be the two worth setting up first.

## 18. Open Questions

_(to be filled)_
