---
title: Intro to Agent Skills
tags:
  - claude
  - skills
  - course
type: reference
source: https://academy.claude.com/courses/introduction-to-agent-skills
created: 2026-08-29
updated: 2026-08-29
---

# Intro to Agent Skills

> [!info] Purpose
> Running reference note for the Claude Academy **Introduction to Agent Skills** course. Companion to [Claude 101] and [Claude Code 101] (§14 there covers the short version).

## 1. What skills are (Lesson 1)

The problem: every PR review you re-describe how you want feedback structured; every commit message you remind Claude of your format; every session you re-explain the team's standards. **Skills fix the repetition.**

A skill is a markdown file that teaches Claude how to do something **once**, and Claude applies it automatically whenever it's relevant. Formally: a folder of instructions and resources Claude Code can discover, centred on a `SKILL.md` file with **name** and **description** in its frontmatter.

```yaml
---
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
---
```

Below the frontmatter go the actual instructions — the checklist, the formatting preferences, whatever Claude needs for that task.

> [!important] The description is the trigger
> Claude compares your request against **all** available skill descriptions and activates the ones that match. Nothing else decides whether a skill fires. Note the shape of the example: a sentence of *what it does*, then a sentence starting **"Use when…"** — that second half is what does the matching work.

### Where skills live
| Location | Scope | Typical contents |
|---|---|---|
| `<local path removed>` | **Personal** — follows me across every project | Commit message style, documentation format, how I like code explained |
| `.claude/skills` (repo root) | **Project** — anyone who clones the repo gets them | Team standards, brand guidelines, fonts and colours |

On **Windows**, personal skills live at `C:/Users/<user>/.claude/skills`.
Project skills are committed to version control alongside the code, so the whole team shares them.

### Skills vs CLAUDE.md vs slash commands
| Mechanism | How it loads | Use for |
|---|---|---|
| **CLAUDE.md** | Into **every** conversation | Always-true rules: "always use TypeScript strict mode" |
| **Skills** | **On demand**, when the description matches. Only name + description sit in context initially | Task-specific expertise |
| **Slash commands** | Only when you **explicitly type** them | Things you want to trigger deliberately |

The illustrative line: *your PR review checklist doesn't need to be in context when you're debugging — it loads when you actually ask for a review.*

When a skill matches, you see it load in the terminal.

### When to use skills
- Code review standards the team follows
- Commit message formats
- Brand guidelines
- Documentation templates for particular doc types
- Debugging checklists for a specific framework

> [!tip] The rule of thumb
> **If you find yourself explaining the same thing to Claude repeatedly, that's a skill waiting to be written.**

### Reflection — for my work
Things I've already repeated enough to justify a skill: the Obsidian note conventions (frontmatter, headings, no wikilinks), the CFA L3 answer format, the forecast evaluation protocol, and the "plan + five clarifying questions before code" rule.

## 2. Creating your first skill (Lesson 2)

### The mechanics
A skill is a **directory** containing a `SKILL.md`. Directory name matches the skill name.

```bash
mkdir -p <local path removed>
```

Then `SKILL.md` inside it:

```markdown
---
name: pr-description
description: Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed
```

Three parts: **name** identifies it, **description** is the matching criteria, and everything after the closing `---` is the instructions Claude follows once activated.

> [!tip] What makes that description work
> It lists **multiple phrasings** of the same intent — "creating a PR", "writing a PR", "summarize changes for a pull request". Semantic matching is good, not psychic; enumerating how you'd actually phrase the request makes it fire reliably.

Note too that the instructions contain a **command to run** (`git diff main...HEAD`), not just formatting rules. A skill can tell Claude how to *gather* what it needs, not only how to present it.

### Testing
Skills load at **startup**, so **restart the session** after creating one. Verify it appears in the available skills list, then trigger it — make changes on a branch and say "write a PR description for my changes". Claude indicates it's using the skill, checks the diff, and produces the same format every time.

### How matching works
1. At startup Claude Code scans **four locations** and loads **only name and description** — not the content.
2. On each request it compares your message against those descriptions. **Semantic**, not keyword: "explain what this function does" matches a skill described as "explain code with visual diagrams" because the *intent* overlaps.
3. On a match you get a **confirmation prompt** before the full skill loads — keeping you aware of what context is being pulled in.
4. After confirming, Claude reads the complete `SKILL.md` and follows it.

### Priority when names collide
1. **Enterprise** (managed settings) — highest
2. **Personal** (`<local path removed>`)
3. **Project** (`.claude/skills` in a repo)
4. **Plugins** — lowest

So organisations can enforce standards through enterprise skills while individuals still customise. An enterprise `code-review` beats your personal `code-review`.

> [!tip] Avoid collisions with specific names
> Not `review` — use `frontend-review`, `backend-review`. Same logic applies to my own: `forecast-eval`, not `eval`.

### Updating and removing
- **Update:** edit the `SKILL.md`.
- **Remove:** delete the directory.
- **Always restart Claude Code** for changes to take effect.

> [!important] Practical consequence
> Because skills load at startup and match on description, iterating on a skill is a loop of *edit → restart → try a realistic phrasing → see if it fires*. If it doesn't fire, the description is wrong before the instructions are.

### My first skill to build
`<local path removed>` — description along the lines of: *"Formats study notes for my Obsidian vault. Use when taking notes, summarising a course or reading, or adding to an existing vault note."* Instructions: frontmatter fields, heading structure, callouts for key rules, no wikilinks, merge into the right section rather than appending.

## 3. Configuration & multi-file skills (Lesson 3)

### Frontmatter fields
| Field | Required | Notes |
|---|---|---|
| `name` | **Yes** | Lowercase letters, numbers, hyphens only. Max 64 chars. Should match the directory name |
| `description` | **Yes** | Max 1,024 chars. **The most important field** — it's what Claude matches on |
| `allowed-tools` | No | Restricts which tools Claude may use while the skill is active |
| `model` | No | Which Claude model to use for the skill |

### Writing descriptions that actually trigger
A good description answers **two questions**: *what does the skill do*, and *when should Claude use it*.

Be explicit. "Your job is to help with docs" tells a person nothing; Claude is the same. If a skill isn't firing when expected, **add more keywords matching how you actually phrase requests**.

### Tool vocabulary
| Tool | What it does |
|---|---|
| **Glob** | Finds files by **name pattern** — `**/*.py` is every Python file at any depth, `src/*.csv` every CSV directly in `src`. `*` is a wildcard, `**` crosses directories. Answers *"which files exist that look like X"* |
| **Grep** | Searches file **contents** by pattern, with regex support. Answers *"where is X mentioned"*. Built on ripgrep |
| **Bash** | Runs shell commands — `ls`, `cat`, `git status`, `pytest`, installing packages. The general escape hatch |
| **Read** | Reads a specific file |

Together: find files by name, search inside them, read one, run anything.

### `allowed-tools`
```yaml
---
name: codebase-onboarding
description: Helps new developers understand how the system works.
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---
```
While active, Claude may use only those tools without asking. Omit the field entirely and nothing is restricted — the normal permission model applies. Useful for read-only tasks, security-sensitive workflows, and guardrails generally.

> [!warning] Correction to the lesson — Bash is NOT read-only
> The course calls `Read, Grep, Glob, Bash` "no editing, no writing", but Bash writes: `echo "x" > file.py` writes, `rm` deletes, `git checkout` discards.
> **For a genuinely read-only skill use `Read, Grep, Glob` and leave Bash out.** Include Bash only when the skill must *run* something, and accept that you've traded away the guarantee.

### Progressive disclosure
Skills share the context window with the conversation, and activating one loads the whole `SKILL.md`. A 2,000-line file wastes context and is miserable to maintain.

Fix: essential instructions in `SKILL.md`, detail in separate files Claude reads **only when needed**. Standard layout:
```
my-skill/
├── SKILL.md
├── scripts/      # executable code
├── references/   # additional documentation
└── assets/       # images, templates, data files
```
Link to them from `SKILL.md` with clear instructions on *when* to load each. Someone asking where to add a component never loads `architecture-guide.md`. **Like having a table of contents in context instead of the entire document.**

Rule of thumb: **keep `SKILL.md` under 500 lines.**

### Scripts — the efficiency trick
Scripts in the skill directory **run without their contents entering context**. Only the *output* consumes tokens.

> [!important] The instruction must say *run*, not *read*
> Tell Claude to **run** the script. If it reads the file instead, the whole point is lost.

Best for: environment validation, data transformations that must be consistent, and operations more reliable as tested code than as generated code.

### When to go multi-file
Past ~500 lines is the crude signal; the real triggers are three:
1. **Branching reference material** — the skill covers several sub-cases and any one request needs only one of them.
2. **Deterministic operations** — a step better as tested code than generated code.
3. **Assets** — templates, images, data. Things that are data rather than instructions.

Stay single-file when the skill is one linear procedure with no branches and nothing to execute.

> [!tip] Applied to my planned skills
> **Obsidian note skill → single file.** One linear procedure, nothing to execute.
> **Forecast evaluation skill → multi-file.** `SKILL.md` holds the protocol; `scripts/backtest_metrics.py` computes MAPE and pinball loss so the numbers are *identical every run*; `references/plot-conventions.md` loads only when making figures.

## 4. Skills vs other Claude Code features (Lesson 4)

Five customization options solving different problems. **Choosing the wrong one adds complexity for nothing.**

| Feature | Nature | Test to apply |
|---|---|---|
| **CLAUDE.md** | Loads into **every** conversation | Should this be true in every conversation about this project? |
| **Skills** | **Request-driven** — load on description match | Is this expertise for a particular *kind of task*? |
| **Hooks** | **Event-driven** — fire on file saves, tool calls | Must this happen every time, regardless of what Claude decides? |
| **Subagents** | **Isolated execution context** | Do I want this done elsewhere and only the answer back? |
| **MCP servers** | External tools and integrations | Different category — adds capability, doesn't shape behaviour |

### CLAUDE.md vs Skills
- **CLAUDE.md:** project-wide standards, constraints ("never modify the database schema"), framework preferences and coding style.
- **Skills:** task-specific expertise, knowledge relevant only sometimes, detailed procedures that would clutter every conversation.

### Skills vs Subagents
The cleanest formulation in the course: **a skill adds knowledge to your current conversation; a subagent runs somewhere else and hands back a result.**

- **Subagent when:** you want isolation — a separate context, different tool access, or a fresh unbiased pass (code review).
- **Skill when:** you want the expertise applied *here*, throughout the conversation.
- **Not a subagent when:** the intermediate details matter to you (you get the summary, not the reasoning), or the task is answerable in one file read (you'd pay a whole extra context for something small).

Firing: **built-in** subagents (Explore, general-purpose) spawn on Claude's own judgement; **custom** ones fire when their `description` matches — same mechanism as skills.

### Skills vs Hooks
- **Hooks:** operations that should run on every file save, validation before specific tool calls, automated side effects of Claude's actions.
- **Skills:** knowledge that informs *how Claude handles requests* — guidelines that affect its reasoning.

### Are hooks really worth it? — my honest take
**For a solo researcher, mostly not yet.** Hooks are a team-and-production tool: their value is guaranteeing something across people who won't all remember. Working alone I *am* the enforcement, and a CLAUDE.md rule followed 90% of the time is fine when I review every diff anyway.

Two exceptions worth setting up:
1. **`PostToolUse` auto-format** running `ruff format` on Python edits. Cheap, set once, removes a category of noise from every diff.
2. **`PreToolUse` block** on anything touching **production industry partner tables** — the day the work points at real data rather than a dev copy. Not tidiness; this is the case where "Claude usually gets it right" isn't good enough.

Everything else waits until it actually annoys me.

### Vocabulary: linter vs formatter
- **Linter** — reads code without running it and flags problems: unused imports, undefined variables, shadowed names, style violations. Python: **`ruff`** (fast, now standard), older `flake8` / `pylint`.
- **Formatter** — rewrites layout without judging correctness: `black`, `ruff format`.
- Linter says *"this is wrong"*; formatter says *"this is untidy — fixed"*. A hook typically runs the **formatter** automatically and leaves the **linter's** findings for you to read.

> [!important] The failure mode the lesson warns against
> Forcing everything into one mechanism. They're **complementary** — a mature setup runs all of them, each doing the one thing it's good at.

## 5. Sharing skills (Lesson 5)

A PR review skill only you use is helpful; the same skill across the team standardises code review. Three distribution methods.

| Method | How | Best for |
|---|---|---|
| **Repository** | Put skills in `.claude/skills` and commit. Anyone who clones gets them; updates arrive on the next pull | Team coding standards, project-specific workflows, skills referencing the codebase structure |
| **Plugins** | A `skills` directory in a plugin project, same folder-per-skill structure. Distribute via a marketplace for others to install | Skills that aren't project-specific and are useful beyond the immediate team |
| **Enterprise managed settings** | Admins deploy org-wide. **Highest priority** — overrides personal, project and plugin skills of the same name | Mandatory standards, security requirements, compliance. *The keyword is "must"* |

Managed settings also support `strictKnownMarketplaces` to control where plugins may be installed from (e.g. an approved GitHub repo or npm scope).

### The `.claude` directory
Holds **agents, hooks, skills and settings** — all version-controlled and shared through normal git workflows.

| Path | Shape | Contents |
|---|---|---|
| `.claude/skills/<name>/SKILL.md` | A **folder** per skill | Can also carry `scripts/`, `references/`, `assets/` |
| `.claude/agents/<name>.md` | A **single flat file** per subagent | Frontmatter configures it; the body is its system prompt |

### `.claude/agents/` — subagent definitions
Each `.md` file **is** a subagent. Create one interactively with `/agents` and Claude writes the file.

```yaml
---
name: frontend-security-accessibility-reviewer
description: "Use this agent when you need to review frontend code for accessibility..."
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch, Skill
model: sonnet
color: blue
skills: accessibility-audit, performance-check
---
```
- `name` — identifies it
- `description` — decides **when Claude delegates to it**
- `tools` — its permitted toolset
- `model` — which model runs it
- `color` — how it appears in the UI, cosmetic
- `skills` — which skills to **preload**

Body = the standing instructions the agent works under.

### The gotcha: subagents don't inherit skills
> [!warning] A subagent starts with a fresh, clean context
> - **Built-in agents (Explore, Plan, Verify) can't access skills at all.**
> - **Custom subagents** can — but **only skills you explicitly list** in the `skills` frontmatter field.
> - Those skills load **when the subagent starts**, not on demand as in the main conversation.
>
> So a forecast-evaluation skill that fires automatically in my main session is **invisible** to a subagent I delegate a review to, unless I name it.

Order of operations: make sure the skills exist in `.claude/skills`, then create the subagent or add the `skills` field to an existing one.

Works well when: you want isolated delegation *with* specific expertise; different subagents need different skills (frontend vs backend reviewer); you want standards enforced in delegated work without relying on prompts.

> [!tip] For me
> **Repository** sharing is the only relevant method for now — commit skills into the industry partner/PhD repo so the analysis is reproducible by anyone who clones it. Plugins and enterprise deployment are for later, or never.

## 6. Troubleshooting skills (Lesson 6)

Failures fall into four categories: doesn't trigger, doesn't load, conflicts, fails at runtime. Most fixes are trivial once you know which category you're in.

> [!tip] Start with the validator
> Run the **agent skills verifier** command (install via `uv` is easiest) from the skill directory or anywhere. It catches **structural** problems before you waste time debugging behaviour.

### Quick checklist
| Symptom | Fix |
|---|---|
| **Not triggering** | Improve the description; add trigger phrases |
| **Not loading** | Check path, file name, YAML syntax |
| **Wrong skill used** | Make descriptions more distinct from each other |
| **Being shadowed** | Check the priority hierarchy; rename |
| **Plugin skills missing** | Clear cache and reinstall |
| **Runtime failure** | Check dependencies, permissions, paths |

### Doesn't trigger — it's the description
Claude uses **semantic matching**: the request must overlap the description in *meaning*. Not enough overlap → no match.

Method:
1. Compare the description against how you're **actually phrasing** requests.
2. Add trigger phrases a user would really say.
3. Test **variations** — "help me profile this", "why is this slow?", "make this faster".
4. Any variation that fails → add those keywords to the description.

That variation test is the useful discipline: don't guess the phrasing, enumerate three or four real ones and check each fires.

### Doesn't load — it's structural
- `SKILL.md` must be **inside a named directory**, not loose at the skills root.
- The filename must be **exactly `SKILL.md`** — caps on SKILL, lowercase `md`.
- Run **`claude --debug`** to see loading errors; look for messages naming your skill. Often points straight at the problem.

Verify by asking Claude "what skills are available".

### Wrong skill fires
Descriptions are too similar. Make them distinct. Specificity doesn't only help Claude decide *when* to use a skill — it **prevents collisions with similar-sounding ones**.

### Priority conflicts
Personal skill ignored? Something higher up shares its name. Enterprise beats personal beats project beats plugins.
Options: **rename to something distinct** (usually easier), or talk to the admin.

### Plugin skills not appearing
Clear the cache, restart Claude Code, reinstall. Still missing → the plugin structure is probably wrong; this is where the validator earns its keep.

### Runtime errors
- **Missing dependencies** — external packages must be installed. **Put dependency info in the skill description** so Claude knows what's needed.
- **Permissions** — scripts need execute permission: `chmod +x`.
- **Path separators** — use **forward slashes everywhere, even on Windows**. (Relevant to me.)

> [!important] Course wrap-up
> "The best skills come from real pain points — start with the instructions you find yourself repeating most often."

## 7. Open Questions

_(to be filled)_
