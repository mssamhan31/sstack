---
title: Intro to Subagents
tags:
  - claude
  - claude-code
  - subagents
  - course
type: reference
source: https://academy.claude.com/courses/introduction-to-subagents
created: 2026-08-29
updated: 2026-08-29
---

# Intro to Subagents

> [!info] Purpose
> Running reference note for the Claude Academy **Introduction to Subagents** course. Companion to [Claude 101], [Claude Code 101] (§13) and [Intro to Agent Skills].

## 1. What subagents are (Lesson 1)

Specialised assistants Claude Code delegates tasks to. **Focused helpers**: each runs in its **own conversation context window**, does the work, and returns a **summary** to the main thread. All the intermediate steps — file reads, searches, tool calls — stay isolated and never touch your main conversation.

### Why they matter
Every tool call, file read and search result is stored in the main context window. That space is finite, and once full, Claude **starts losing track of earlier parts of the conversation**.

A subagent receives exactly two things:
1. **A custom system prompt** from its configuration file, defining its role and behaviour.
2. **A task description** written by the parent agent, based on what you asked for.

It then works alone — reading, searching, editing as needed. When finished, **only a summary returns**, and **the entire subagent conversation is discarded**.

> [!important] The trade, stated plainly
> You get the answer without the noise of the journey. **The cost is visibility: you lose sight of how the subagent reached its conclusion.**
> That's the whole decision. Delegate when you want the conclusion; stay inline when the reasoning matters to you.

### The worked example
Exploring an unfamiliar codebase, asking which service handles refunds:
- **Without a subagent** — Claude reads 15 files, runs several searches, traces function calls. All of it lands in your context, for one fact.
- **With a subagent** — Explore spins up, does the digging in its own context, hands back a focused answer. Your main window records only **the question and the summary**.

### Built-in subagents
| Subagent | For |
|---|---|
| **General purpose** | Multi-step tasks needing both exploration *and* action |
| **Explore** | Fast searching and navigation of codebases |
| **Plan** | Research and analysis during plan mode, before a plan is presented |

### Custom subagents
Your own, with custom system prompts and tool access — a code reviewer, a test writer, a documentation generator. Defined as `.md` files in `.claude/agents/`.

### Three benefits
1. **Break work into focused pieces** — each subagent concentrates on one task.
2. **Keep the main context clean** — all intermediate work is isolated.
3. **Return just what you need** — a concise summary.

> [!tip] The practical payoff
> The less noise in the main context, **the longer and more effectively you can work** in a single session. Subagents are a stamina mechanism as much as an organisation one.

## 2. Creating a subagent (Lesson 2)

Custom subagents specialise: reviewing code, writing tests, checking documentation. Defined as **markdown files with YAML frontmatter** telling Claude *when* to use it and *how* it should behave.

### The `/agents` flow
`/agents` → **Create new agent**. Steps:

1. **Scope** — *Project-level* (this project only) or *User-level* (all projects on this machine).
2. **How to create** — write it manually, or (**recommended**) describe what you want and let Claude generate the name, description and system prompt.
3. **Tools** — categories: read-only, edit, execution, MCP, other.
4. **Model** — `haiku` (fast, lightweight) · `sonnet` (middle ground) · `opus` (complex analysis) · `inherit` (whatever the main conversation is running).
5. **Colour** — shows in the UI so you can tell which subagent is active.

> [!tip] Think about what it actually needs
> A code reviewer **doesn't need edit tools** — it should read and analyse, not change. But keep **execution tools** on so it can see pending changes (run `git diff`).
> Model choice is a real cost lever: `haiku` for mechanical sweeps, `sonnet` for most review, `opus` only when the judgement is hard.

### The config file
Saved to `.claude/agents/<name>.md`.

```markdown
---
name: code-quality-reviewer
description: Use this agent when you need to review recently written or modified code for quality, security, and best practice compliance.
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch
model: sonnet
color: purple
---

You are an expert code reviewer specializing in quality assurance, security best practices, and
adherence to project standards. Your role is to thoroughly examine recently written or modified code
and identify issues that could impact reliability, security, maintainability, or performance.
```

| Field | Purpose |
|---|---|
| `name` | Unique identifier. Reference it by asking Claude, or explicitly with **`@agent code-quality-reviewer`** |
| `description` | **Controls when Claude delegates.** Must be a **single line** — use escaped `\n` for breaks. Can include example conversations |
| `tools` | What it can access; editable here any time |
| `model` | `sonnet` / `opus` / `haiku` / `inherit` |
| `color` | UI identification |

### The system prompt
Everything **below the frontmatter** is the system prompt: what to focus on, how to analyse, **and how to report findings back to the main agent**.

> [!important] This is where a subagent is won or lost
> "A well-written system prompt is the difference between a useful subagent and one that misses the point."
> Since only a summary returns, **specifying the output structure is as important as specifying the analysis.** Say what a finding looks like — severity, file:line, why it matters — or you get prose you can't act on.

### Making Claude delegate automatically
- Include the word **"proactively"** in the description: *"Proactively suggest running this agent after major code changes…"*
- Add **example conversations** to the description. The more concrete the examples, the better Claude judges when to delegate.

### Testing
Make some changes and ask Claude to review them. **If it isn't being used when you expect, the description is the problem** — add specific examples and trigger scenarios.

> [!tip] Same lesson as skills
> Trigger failures are always description failures. Skills and subagents share the mechanism: a description that says *when*, enumerating real phrasings, beats one that says *what*.

## 3. Designing effective subagents (Lesson 3)

A badly configured subagent **wanders, runs too long, or returns output the main agent can't use**. Four fixes.

### How the config is actually used
When you send a message, the **name and description of every available subagent** are injected into the main agent's system prompt. That's how it decides which to launch.

> [!important] The description does *two* jobs
> 1. It decides **when** a subagent is launched.
> 2. When launching, the main agent **writes the input prompt** for the subagent — **using the description as guidance**.
>
> So the description doesn't only control *when* it runs, it shapes **what it's told to do**.

### Descriptions that shape the input prompt
Generic description → the main agent writes something vague like *"use git diff to find the current changes"*, leaving the subagent to guess which files matter.

Add to the description: *"You must tell the agent precisely which files you want it to review."* → the main agent now writes an input prompt **listing the actual files**.

Same trick generalises: adding *"return sources that can be cited"* to a web-search subagent's description makes the main agent include that instruction when delegating.

### Defining an output format — the single biggest improvement
Put a structured output format in the **system prompt**. It does two things:
- **Creates natural stopping points** — the subagent knows it's done when every section is filled.
- **Prevents overrunning** — without a defined output, subagents can't judge when enough research is enough, and run far longer than needed.

Example for a code reviewer:
```
1. Summary: brief overview of what was reviewed and overall assessment
2. Critical Issues: security vulnerabilities, data integrity risks, logic errors — must fix immediately
3. Major Issues: quality problems, architecture misalignment, significant performance concerns
4. Minor Issues: style inconsistencies, documentation gaps, minor optimisations
5. Recommendations: improvements, refactoring opportunities, best practices
6. Approval Status: ready to merge/deploy, or requires changes
```

### Reporting obstacles
If a subagent solves a dependency issue or discovers a command needs particular flags, **that must come back in the summary** — otherwise the main thread rediscovers it, wasting time and tokens.

Surface: setup issues and environment quirks · workarounds discovered · commands needing special flags or config · dependencies or imports that caused problems.

The way to get it is to **ask for it explicitly in the output format**:
```
7. Obstacles Encountered: report setup issues, workarounds discovered, environment quirks,
   commands that needed a special flag or configuration, dependencies or imports that caused problems.
```

### Limiting tool access
Only the tools the job needs. Prevents unintended side effects, and clarifies each subagent's role when you have several.

| Subagent type | Tools |
|---|---|
| **Research / read-only** | `Glob`, `Grep`, `Read` — cannot modify files |
| **Code reviewer** | + `Bash` (to run `git diff` and see what changed), still **no** `Edit`/`Write` |
| **Styling / code modification** | `Edit` and `Write` — its job *is* to change code |

**Vocabulary refresher:** **Glob** finds files by *name* (`**/*.py`, `data/*.csv`) — "which files look like this". **Grep** searches *inside* files for text or a pattern — "where is this mentioned". Glob finds the haystacks, grep searches within them; with `Read` that's the complete read-only toolkit.

### The four characteristics of an effective subagent
1. **Specific description** — steers both *when* it launches and *what it's told*.
2. **Structured output** — so it knows when it's done and returns something usable.
3. **Obstacle reporting** — so the main thread doesn't rediscover solutions.
4. **Limited tool access** — read-only for research, `Bash` for reviewers, `Edit`/`Write` only where changing code is the point.

> [!tip] Why these four
> Each is simple alone; together they turn a subagent from *"something that vaguely tries to help"* into a **focused, predictable worker that finishes on time and reports clearly**. Note that three of the four are really about the *boundary* — what goes in, what comes out, what it's allowed to touch — not about intelligence.

## 4. Using subagents effectively (Lesson 4)

> [!important] THE DECISION RULE — one question
> **Does the intermediate work matter?**
> **No** — you just need the final result → **delegate to a subagent.**
> **Yes** — you need to see and react to what's happening along the way → **keep it in the main thread.**

The underlying principle: **subagents work when exploration is separate from execution.** If each step depends on what the previous step discovered, that work belongs in the main thread.

## ⭐ WHERE SUBAGENTS SHINE

### 1. Research & exploration
The classic case. Investigating how authentication works in an unfamiliar codebase: the main thread needs to know *where the JWT is validated*, not every file searched along the way.

The subagent reads dozens of files, traces function calls, explores code paths — all of it staying in its own context. The main thread receives:
```
JWT validation happens in middleware/auth.js line 42,
called from the Express router in route/api.js
```
Heavy lifting done elsewhere; main thread gets exactly what it needs to move forward.

### 2. Code review with fresh eyes
> [!important] Why this works — the bias problem
> **Claude reviews code more effectively when the code is presented as authored by someone else.** If you built a feature over many turns with the main thread, asking that *same* thread to review it produces **weak feedback** — it was involved in creating the code and can't see it freshly.

A reviewer subagent sees the changes in a separate context: runs `git diff`, reads the modified files, applies its review criteria **without the history of how the code was written**. Bonus: project-specific review standards live in the subagent's system prompt, so criteria stay consistent across the team.

### 3. Custom system prompts — a genuinely different voice
> [!important] Claude Code's default prompt is concise and code-focused
> Great for coding. **Wrong for everything else.** This is why some work needs a subagent (or skill) with different instructions rather than better prompting in the main thread.

- **Copywriting subagent** — instructions about tone, audience and style. The default prompt tends toward concise technical writing, which is *not* what a landing page or email campaign needs.
- **Styling subagent** — pointed at your design system files. Those load into its context automatically, so it knows colour variables, spacing conventions and component patterns before writing any CSS.

## ⚠️ WHERE SUBAGENTS HURT

The overhead — lost visibility, findings compressed into a summary — only pays off when the subagent does something the main thread **can't**. Three anti-patterns:

### 1. "Expert" personas
"You are a Python expert", "you are a Kubernetes specialist" — **add no value.** Claude already has that knowledge. There is nothing an expert-persona subagent can do that the main thread can't do directly.

### 2. Sequential pipelines ← the big one
A three-agent flow — reproduce the bug → debug it → fix it — **fails.** Pipelines only work when tasks are **truly independent**. They break when each step depends on discoveries from the previous one, and **bug fixing almost always does**. Information is lost in the handoff between agents.

### 3. Test runners
A subagent that returns "tests failed" **hides the output you need**. You then write extra debug scripts to recover details that would have been visible directly. The course notes the test-runner pattern **performed worst of all configurations tested.**

### Summary table
| Use subagents for | Avoid subagents for |
|---|---|
| Research and exploration | "Expert" personas that add no real capability |
| Code reviews | Multi-step pipelines where each step depends on the last |
| Tasks needing a custom system prompt (copywriting, styling) | Running tests where you need full output to debug |

> [!tip] My takeaway
> Delegate the **wide** work (search, review, anything needing a different voice). Keep the **deep, chained** work — debugging, diagnosis, iterative fixing — in the main thread where I can see each step and react.

## 5. Open Questions

_(to be filled)_
