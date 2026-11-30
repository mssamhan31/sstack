---
title: Introduction to Claude Cowork
tags:
  - claude
  - cowork
  - course
type: reference
source: https://academy.claude.com/courses/introduction-to-claude-cowork
created: 2026-08-29
updated: 2026-08-29
---

# Introduction to Claude Cowork

> [!info] Purpose
> Running reference note for the Claude Academy **Introduction to Claude Cowork** course. Companion to [Claude 101], [Claude Code 101], [Intro to Agent Skills] and [Intro to Subagents].

## 1. What Cowork is (Lesson 1)

A mode of Claude inside the desktop app where Claude **works on tasks alongside you**. You point it at a folder on your computer, connect the apps where your work lives (Gmail, Slack, Google Drive, calendar), and describe what you want done. Claude makes a plan, works the steps, uses the tools and files it needs, and **saves a real deliverable back to your folder**. Can also run in the cloud (beta, eligible plans) so tasks start and get checked from the web or mobile.

> [!important] The mental model that matters most
> **Cowork is about delegating, not just chatting.**
> Most people arriving from Chat instinctively type a question, read the reply, type a follow-up, iterate. That works in Cowork too — but **you get the most out of it when you reach for it for the work you'd normally do yourself, not the work you'd normally ask about.**
> The course calls this "the single biggest shift for new Cowork users to make".

Chat isn't replaced. It's still where you think through problems, draft and refine, brainstorm, and use Claude as a sounding board. What Cowork *adds* is handing over an **entire piece of work** — context-gathering, analysis, file production, tool use — and getting it back completed.

### The mechanical difference
- **Chat** is turn-by-turn. It can pull from your tools, but **you stitch the steps together yourself**. Purpose-built for bounded exchanges and quick thinking.
- **Cowork** sustains a whole piece of work: **pulls from many tools at once, runs multi-step plans, returns the finished output.** That's the gap uploading files to Chat can't close.

### Anatomy of a good Cowork task
> *"What did we decide about pricing last quarter? Look across the meeting notes in the Q3 Sales folder, my emails from the sales team, the leadership Slack, and the proposal decks — pull it all together and write me a one-page summary I can send to the exec team."*

Four ingredients: **local files · multiple tools · multiple steps · a real deliverable.** That's the shape of work Cowork takes off your plate.

### Cowork works *in* your environment, not adjacent to it
| Where | What it does |
|---|---|
| **On your files** | Reads what's in the folder you point it at, writes finished outputs back |
| **In your apps** | Pulls context from connected email, calendar, messaging, drive, CRM |
| **In your browser** | For web tools with no connector, Claude in Chrome reads and acts on the page — dashboards, portals, anything behind a login |
| **With your tools** | **Takes action**, rather than describing what to do |

### Staying in control
Claude shows you its **plan before starting**, by default **asks before actions that matter** (sending, deleting, sharing), and lets you **steer at any point**.

### Chat vs Cowork vs Code
| | **Chat** | **Cowork** | **Code** |
|---|---|---|---|
| One line | **Thinking** with Claude | **Delegating** to Claude | **Building software** with Claude |
| Shape | A conversation — you ask, draft, brainstorm, think out loud | A workspace — point at a folder and your tools, describe an outcome | An agentic coding tool inside a codebase |
| Best for | Questions and exploring ideas; drafting something you'll polish; anything fitting one response | Multi-step work across files and tools; real deliverables (docs, decks, sheets); work you set in motion and come back to | Working in a repo; building or refactoring across source files; developer work, not document work |

> [!tip] The recap
> **Chat = think. Cowork = delegate. Code = build.** Most knowledge workers live in Chat and Cowork, and use them for very different things.

### Reflection prompt (carried forward)
Think of a recent task where **the value was in the doing, not the thinking** — spanned multiple tools, ended in a deliverable assembled by hand, or recurs weekly. Revisit in Lesson 3 (use cases) and Lesson 4 (first delegated task).

## 2. Setting up Cowork (Lesson 2)

Runs in the **desktop app** (Mac and Windows), or **in the cloud** (beta, eligible plans) from web and mobile. Desktop is where Claude works directly with local files. Install from claude.com/download → sign in → choose Cowork. Not visible? You may need a paid plan or a newer app version.

### Pointing Claude at a folder
Click **Work in a project or folder** in the prompt bar and pick a folder.

> [!important] The single most important setup choice per task
> The folder is where the work lives. Claude **reads every file inside** — Word, Excel, PDF, PowerPoint, whatever's there — and **saves finished outputs back to the same place**.

**Scope it to one project or stream of work.** Claude doesn't need your entire Documents folder, just the one holding the files the task needs. **Pick the smallest folder that holds what the task needs**; you can always add another later.

> [!important] This is THE difference from Chat
> The folder is **read AND write**. Claude can open your files, edit them, create new ones, organise them.
> In Chat, Claude reads what you upload but **cannot save anything back to your computer**. In Cowork it can.

Pick a folder with **real context** — source materials, relevant documents, templates. Cowork is only as useful as the context it has.

> [!warning] Cloud files behave differently
> What a connector allows **varies**. Many — including the default **Google Drive and M365 connectors — are read-and-search only**; others can create or edit. Check each connector's description when enabling it.
> Your **working folder** is where Claude edits files directly, so that's where documents get built and revised.
> A **cloud session reaches your connectors, not the folders on your computer** — start file work from the desktop when the files live on your machine.

### Connectors
Set up once in **Customize**, then toggle per task. Common first ones:
- **Email and calendar** — Outlook via M365, or Gmail. Meeting context, follow-up drafts, finding past threads.
- **Messaging** — Slack, or Teams via M365. Channel history, synthesising what the team said.
- **Cloud storage** — SharePoint/OneDrive via M365, Google Drive, Box.
- **CRM and project tools** — Notion, HubSpot, Asana, Linear.

Once on, reference them naturally: *"check what the team said in Slack about the launch"*, *"find the customer follow-up email from last quarter"*. Claude knows where to look.

**No connector?** Claude in Chrome is the bridge for internal dashboards, vendor portals, and anything behind a login. "No connector" doesn't mean out of reach. (May not be available on some enterprise plans.)

### The permissions model
Choosing a folder automatically authorises read and write inside it. Beyond that, two modes:

| Mode | Behaviour | Best for |
|---|---|---|
| **Ask before acting** (default) | Pauses for approval before each action touching the outside world — sending email, posting a message, sharing a file | New tools, unfamiliar files, anything to watch closely |
| **Act without asking** | No pausing. Faster, riskier | When actively supervising, with trusted files and sites |

> [!warning] The one constant
> **Claude always asks before permanently deleting a file — in both modes, no exceptions, cannot be skipped.**

Also under your control (same as Chat): which **connectors and MCPs** Claude can reach and how often each asks; **web access** — your org's admin can disable web search, and you can limit which sites Claude in Chrome may visit.

> [!tip] Why the permissions model matters
> "You can hand Claude a substantial piece of work, knowing it won't take an action that surprises you. That's what 'delegating, not just chatting' actually feels like — **and it only works because the permissions model is doing real work in the background**."

### The setup exercise
1. **Pick a folder with real work in it** — an actual project. If not ready to point at the live folder, copy contents into a new one. **Use real material, not toy files.**
2. **Connect one app** — where most of your context lives. Email and cloud storage are usually highest value first.
3. **Ask for a summary of the folder:**
   > *"Take a look at everything in this folder and write me a brief on what you've learned — what's in the folder, how the documents relate to one another, any surprising insights, or other information you think would be pertinent to share."*
4. **Check the brief against your own knowledge.** What did Claude catch that you missed? What did it miss or get wrong? What surprised you?

Step 4 is the eval habit again (Claude 101 §3): test it against something where you already know the answer.

## 3. What Cowork can do for you (Lesson 3)

### The three patterns — how to recognise a Cowork task
| Pattern | Signal | Examples |
|---|---|---|
| **1. Multi-step** | The task needs several steps: gather context → compare sources → research → draft → format | Triage a week of customer-feedback emails into themes with example quotes · Pull figures from three reports and a spreadsheet into one interactive dashboard |
| **2. Lives in real files** | The **output is a real artifact** (Word, spreadsheet, deck, PDF) *and* the **inputs are real files** Claude reads, edits and saves back | A formatted client proposal from your standard template plus meeting notes · A monthly metrics report assembled from raw spreadsheets, with charts |
| **3. Spans multiple tools** | The work touches Gmail, Slack, M365, calendar, CRM — reached through connectors | Draft follow-up emails in Outlook from the calendar invite, attendee list and meeting notes · Search Slack for everything said about a launch and synthesise an update |

> [!important] The distinction from Chat, per pattern
> **Pattern 2:** *"Chat can produce a new document; Cowork works on the files you already have."*
> **Pattern 3:** Chat connects to tools too — the difference is Cowork **plans across them and runs the whole sequence as one delegation**, instead of you stitching steps together one prompt at a time.

> [!tip] The through-line
> Work that used to mean juggling steps, files and tools **in your own head** can now be handed off as a single task. When you spot that shape, give it to Cowork.

### Scheduled tasks
Set up once, runs on a cadence.

Two ways in:
1. **Fresh** — type `/schedule`, describe the task and cadence, Claude drafts a prompt to review and accept.
2. **The more natural path** — **do the task once**, confirm the output looks right, **then `/schedule`** to turn that exact process into a recurring one.

Cadences: hourly, daily, weekdays, or manual.

> [!warning] Where a scheduled task runs depends on where Cowork runs
> **Cloud** — runs at its set time, **computer doesn't need to be on**, works through your **cloud connectors, not local folders**.
> **Desktop** — runs only when your computer is on and Claude is running. Laptop closed, asleep or off? Claude picks it up when you're back and tells you it was delayed.
> **A scheduled task keeps running where it was created.** A desktop task stays on the desktop.

Ideas worth scheduling: a Friday review (what shipped, decisions made in Slack/Teams, next week's preview) · a monthly metrics roll-up from spreadsheets on the 1st · a morning briefing for the day's meetings drawing on past notes and email threads.

### Cowork in the cloud
The third case: work you start **while nowhere near your computer**. Start a task from your phone, check it from any browser, pick up the deliverable at your desk. Nothing to leave on or keep awake.

> [!warning] Two things to know before relying on it
> 1. **A cloud session reaches your connectors, not the folders on your computer.** Files only on your machine → start from the desktop app.
> 2. **Where you start a task is where it runs.** Started from web/mobile → cloud. Started from desktop → your desktop, with local folders, needing the computer on. **A session stays where it started — to change where the work happens, start a new session.**

Examples: on the commute, ask from your phone for a one-pager summarising last quarter's support tickets, review it at your desk · at an offsite, ask it to compare revised vendor contract terms against last year's agreement in Drive and list every change.

Availability varies by plan and organisation as the beta rolls out.

### 📌 Scheduling ideas — to set up LATER (parked, not built yet)

> [!note] Backlog, captured 2026-08-29
> Not implemented. Revisit once Cowork is set up with a working folder and the relevant connectors.

**PhD / industry partner**
- **Monday research brief** — new arXiv and IEEE papers on **net-load forecasting** and **probabilistic forecasting**. Weekly.
- **Weekly progress nudge** — log **PyNNLF / PyNRPF** progress against the **March 2028 submission timeline**.

**Admin with deadlines**
- Reminders tied to the **16 September supervisor meeting**.
- **GRS reply to Pip.**
- **Judge follow-ups** for the **PGC Research Awards**.

**Career**
- **Monthly scan** of **IsDB**, **ADB** and **Australian energy** postings, ahead of the **June 2027 deadline**.

**Personal**
- News digest — **Australia, Indonesia**, and other regions of interest.

> [!tip] When building these
> Follow the lesson's advice: **run each one manually once**, check the output, *then* `/schedule` it. Also decide **desktop vs cloud** per task — anything needing local files must run on the desktop; the news and job-posting scans are pure connector/web work and suit the cloud, so they run without the laptop being on.

### Bringing it together
> [!important] The division of labour
> **The patterns tell you *what* is worth handing off. Scheduled tasks and cloud tell you *when* and *where* the handoff happens.**
> **The judgment stays with you: Claude plans, executes, and asks. You decide what gets sent, shared, or shipped.**

### Reflection — a task of mine matching a pattern
Candidates: assembling a weekly research log from notebooks and results files (multi-step + file-based) · a monthly forecast-performance report from raw output spreadsheets with charts (pattern 2) · a Friday summary of what changed in the industry partner data pipeline (schedulable).

## 4. Handing Cowork your first task (Lesson 4)

> [!important] The rhythm
> "Less like prompting a chatbot and more like **briefing a smart colleague who's about to disappear into a task and come back with something done**."

### A good Cowork prompt does three things
1. **Names the deliverable** — "a one-page brief", "a slide for the QBR", "a ranked list with notes per candidate". Specifics about **format and length save a regenerate**.
2. **Names the inputs** — which folder, which channels, which date range, which application. *Cowork is only as good as the context you point it at.*
3. **Names the nuance Claude couldn't guess** — e.g. *"I want base, best and worst case scenarios that also account for the 3 new locations we opened in Q3 last year."* This directs the output **and supplies expertise Claude can't see**.

Leave any of the three out and Cowork will usually ask for it.

> [!tip] The trade
> This feels like more upfront work than chatbot prompting — **it is**. The trade: more of the back-and-forth happens **before** Claude starts, instead of across five rounds of *"actually, can you also…"*

### Clarifying questions are the mechanism, not friction
Claude asks before it commits. In Chat, context arrives turn by turn as you collaborate. In **Cowork you delegate and it returns a completed artifact** — so anything that might trip it up has to surface **before** it dives in.

Most are easy: pick from a couple of options, or answer in your own words. Example from the lesson: *"I see two memos in this folder — `Q2-board-memo.docx` and `Q2-board-memo-FINAL.docx`. Which should I match?"*

### Steering mid-task
Watch the plan and progress. Going off-track — wrong source, format, tone — **interrupt**. If it's substantially off, stop the run, refine the prompt, restart with what you learned.

> [!warning] Resist the Chat instinct
> Most people wait for the response to finish and then regenerate. **Don't.** Cowork is **built for course corrections** and **the cost of a redirect is low**. It picks up from where it was.

### Reviewing the deliverable
> [!important] The finished deliverable is the artifact, not the chat
> Claude changed **the files on your computer**. Preview in the app, or just open the file in your folder.

Review it "the way you'd read a draft from someone you trust but don't yet fully know" — **discernment on**. Check:
- **Does it meet the actual objective?** Or something subtly different from what you asked?
- **Are the facts accurate?** Ask Claude which documents it pulled from, then **check them yourself**.
- **Does anything sound made up?** A specific date, name or quote you can't trace to an input is **a flag, not a feature**.

Then:
- **Mostly right** → tell Claude what to change rather than starting over. It remembers the conversation and **edits faster than it regenerates**.
- **Wrong in a load-bearing way** → the prompt was **missing the load-bearing context**. Supply it and ask for adjustments.

> [!tip] The diagnostic worth remembering
> A deliverable that's wrong in a fundamental way is almost never a Claude failure — it's a **missing-context failure**. Find what you didn't say, rather than re-rolling the same prompt.

## 5. Getting better results faster — the four building blocks (Lesson 5)

Lesson 4 delivered one task. This module adds **the part that compounds**: the more Claude knows about you, your work and how your team does things, the better *and faster* the next deliverable.

| Block | What Cowork learns | What it unlocks |
|---|---|---|
| **Global instructions** | **Who you are and how you work** | Every task starts already calibrated to your role, formats and preferences |
| **Projects** | **The context of one stream of work** | Inside the project, Cowork works like someone already on the team — with the files, the history, the decisions to date |
| **Skills** | **How a specific process should be done** | When a matching task appears, it runs the way your team would: your templates, standards, steps |
| **Plugins** | **The expertise of your role or field** | Generalist → specialist, with the workflows, connectors and know-how someone in your seat needs |

> [!important] Independent, and they compound
> Each gives Claude something it can **carry forward**, so context supplied once keeps paying off.

### The order you actually adopt them
> [!tip] Don't start with all four on Day 1
> - Work in Cowork a while → you notice which **global instructions** belong in every conversation.
> - Recurring workstreams surface → those become **projects**.
> - **Explaining the same workflow more than once** → that's your first **skill**.
> - You and the team perfect a process → **plugins**, once there's something worth sharing.
>
> Same trigger as CLAUDE.md and skills throughout these courses: **build it when the repetition tells you to, not in advance.**

Lesson 6 covers global instructions and projects (the layer most people set up first); 7 and 8 cover skills and plugins.

## 6. Standing context — global instructions & projects (Lesson 6)

> [!important] Cowork's memory is different from Chat's
> In **Chat**, memory builds itself — turn it on and Claude learns from conversations automatically.
> In **Cowork**, the context carrying task to task is **mostly the context you set up**: global instructions (every session) and projects (where memory *does* build automatically, but only inside the project).

Most people start with global instructions and add projects as recurring work surfaces.

### Global instructions — the standing brief
Written once in **Settings → Cowork → Global instructions → Edit**, referenced in **every session — every chat, every scheduled task**.

What belongs in it:
- **Who you are and what you do.**
- **Shorthand and acronyms** you use — so Claude never has to ask what "the QBR deck" is.
- **How you like output delivered** — format, length, tone.

Worked example from the course (in-house counsel): role and contract types · apply the house redline playbook, surfacing indemnity, limitation-of-liability and termination clauses first · standard redline conventions · *never* produce final external language — every output ends "draft — needs your review before sending."

> [!tip] It doesn't need to be complete on day one
> As you work, you'll notice **corrections you keep giving** — "lead with the bottom line", "don't use Oxford commas". **Those are the global-instruction candidates.** (Same trigger rule as CLAUDE.md and skills.)

### Projects — a scoped workspace for one stream of work
**Global instructions cover *you*. Projects cover *what you're working on*.**

Three things you set up, one Claude builds:
| Element | Who supplies it |
|---|---|
| **Instructions** | You — like global instructions but scoped here. *"This project is for our weekly transformation team meetings…"* |
| **Scheduled tasks** | You — recurring runs belonging to the project (Friday status pull, pre-meeting brief, month-end rollup). Set up from a conversation inside the project; they run **with the project's context** every time |
| **Context** | You — one or more folders or links every conversation in the project can reach |
| **Memory** | **Claude** — what it learns from conversations inside the project. Builds over time; you don't write it |

> [!important] Memory is what makes projects worth it
> Outside a project, each session starts fresh apart from your global instructions.
> **Inside one, every conversation adds to what Claude knows** — so the next task opens already holding the client's situation, last week's decisions, and what's still open.

Streams of work that suit a project:
- **A client or account** — meeting notes, deliverables, standing instructions. Every prep, follow-up and review happens inside it, and Claude picks up the relationship as it goes.
- **A recurring deliverable** — the monthly report, quarterly review, weekly leadership update. Each cycle is a new conversation building on the last.
- **A launch or initiative** — briefs, decisions, status updates, in one place until it ships. Lives as long as the initiative does.

### Three ways to start a project
| Route | When |
|---|---|
| **From scratch** | Start empty, add instructions and context as you go |
| **From an existing folder** | Point at a folder you already work out of — it becomes the project's working directory |
| **From a Chat project** | Transition instructions and knowledge over. **One-way only — changes in Cowork don't sync back to Chat** |

Create via **Projects** in the Cowork sidebar → **New project**. Working folder, instructions and connectors are all changeable later.

### Try it now — starter template
```
I'm a [role] at [company], working on [main 1–2 streams of work].
Here are some common [acronyms/shorthand] you need to know.
Most of my deliverables are [docs, decks, briefs, models].
I want updates and briefs concise — lead with the recommendation, keep background to one paragraph.
I like to review the .md previews before creating the final document file.
```
Then create **one project** for a current recurring stream, pointed at the folder where the materials already live.

> [!tip] My candidates
> **Global instructions** — already largely written (my custom instructions: PhD load forecasting at university with industry partner, Databricks/PowerBI, CFA study, concise paragraphs, plan-and-five-questions before code).
> **Projects** — one per thesis chapter or model (PyNNLF, PyNRPF); one for the industry partner collaboration; one for CFA L3 study.

## 7. Skills in Cowork (Lesson 7)

A skill is a **reusable playbook** — a folder of files and resources teaching Claude how to do a kind of work **the way you'd want it done**. Matching task → Claude loads the playbook and follows it.

**Automatic by default.** You don't invoke by name; Claude notices a task matching an installed skill and loads it. You *can* be explicit — *"use the board memo drafting skill"* — when you want to.

### The four building blocks inside a skill
| Block | What it is | Why it's there |
|---|---|---|
| **Instructions** (`SKILL.md`) | What the skill does, when to use it, how to do it. **Write it like a runbook for a new colleague** — specific enough that they could do the work | The process itself |
| **Assets** | Logos, brand templates, slide masters, fonts | **Raw materials** for producing real-looking output |
| **References** | Examples of good output, style guides, clause libraries — *"the past work you'd hand a new teammate as the bar to match"* | **How Claude learns what "good" looks like** |
| **Scripts** | Small code for the parts that should happen **identically every time** — a variance calculation, a structured comparison, a chart formatter | Consistency, not intelligence |

> [!important] The mix follows the work
> Some skills are just a `SKILL.md`, and that's fine. Others add a brand asset folder. Others use all four. **Include what needs to be included, nothing more.**

> [!tip] Why this matters
> "Cowork is a coworker that can act on your behalf — and **skills are how you get it to do the work the way it should be done**."
> Instructions say *what*; assets give the *materials*; references show *what good looks like*; scripts run the repeatable parts *the same way every time*.

### Building a skill with Claude — the fast path
Start a new Cowork conversation:
> *"I want to build a skill for [the recurring process you're tired of re-explaining]. Walk me through what you need to know."*

Claude asks: what it should do · when it should trigger · what good output looks like · what resources should inform it. **Answer specifically — point at real examples, real templates, real prior outputs.** Output is a ready-to-install skill folder.

Find installed skills in **Customize**. To change one, just tell Claude the correction — *"add a step that flags any deal over $100K that slipped two stages"* — and it **updates the skill in place**.

> [!note] Skills work everywhere
> Including inside projects. A variance-analysis skill fires whenever variance analysis is the task — default Cowork session or a specific finance project.

### The References block is the underrated one
Worth noting against my planned skills: I'd been thinking of skills as *instructions*. **References are how a skill learns my standard** — for the thesis-writing skill, that means attaching a chapter my supervisor approved; for the forecast-eval skill, a past evaluation table I was happy with. Cheaper and more reliable than trying to describe the standard in prose.

## 8. Plugins (Lesson 8)

**A skill is one playbook. A plugin is several** — skills, plus the **connectors** and **subagents** they depend on, packaged around a *job*.

> [!note] Subagent, as defined here
> A purpose-built helper a skill can spin up to handle one part of the work **in its own context** — a research subagent for a research step, a drafting subagent for a drafting step.

> [!important] What a plugin really buys
> "Install a finance plugin and Claude knows the way your team analyses equities. Install a legal plugin and it knows your contract playbook."
> **The expertise travels with the install, not the person.** That's the point — it's a knowledge-transfer mechanism, not just a convenience bundle.

Anthropic publishes plugins for common roles — finance, legal, sales, marketing, customer support, product management. Install off the shelf, customise, or build your own.

### Two shapes
| Shape | Structure | Example |
|---|---|---|
| **1. An end-to-end process** | Skills for each **sequential step**, so the whole process runs as one | A **monthly-close** plugin: pull the actuals → build the variance table → draft the board memo |
| **2. A team's most-used skills** | Independent skills the team **reaches for most**, bundled | A **finance** plugin: variance analysis, financial modelling, investment-memo drafting, quarterly reports |

Either way, **a plugin is a package built around workflows**: *"renewal prep for our customer success team"*, *"equity research for our fund"*, *"the monthly board cycle for the CFO's office"*.

> [!warning] Stay in the loop
> A plugin lets Claude run your workflows — **the output is still yours to review.**

### Installing
**Customize → Plugins** in Cowork. Browse, **Install**, approve the connectors it uses. Skills become available immediately.

### Customising — the important part
> [!important] A marketplace plugin is a strong default, not a final answer
> The skills and connectors inside use a **generic** version of the workflow. Your team has its own templates, definitions and steps.

**Customize → Plugins → [name] → Customize** opens a **new Cowork task** where you and Claude tailor it. Point it at assets, share context, upload examples to use as a base. Example prompt:
> *"Here are our last three red-lined NDAs. Update the `/nda-triage` skill in this plugin so the format and tone match these."*

Claude adapts the plugin **in place**. *The more you shape it to the team's actual work, the more leverage it produces.*

### Building your own
Work with Cowork: it bundles the skills, includes the connectors they depend on, and packages it for installation.

> [!tip] How teams actually get there
> **Start small. One skill for the most repetitive task. Then another.** By the time there are three or four skills plus the connectors that matter, **it's a plugin worth sharing.**
> Check **Customize → Plugins → Directory** first — your admin may already have published one.

### Try it now
```
/setup-cowork
```
Starts a short interview: Claude asks about the type of work you do, then suggests a plugin that fits. Add it straight from chat, test it in the conversation, then customise.

> [!tip] For me
> No role plugin fits "PhD load-forecasting researcher" off the shelf. But the path is clear: my five planned skills **are** the plugin, eventually. Build them one at a time; once forecast-eval, thesis-writing and databricks-house-style exist and work, bundling them is the natural step — and would be genuinely useful to hand to a future student or to the industry partner team.

## 9. Claude in Chrome (Lesson 9)

**The bridge for tools that have no connector.** Anything living in a browser, Claude can read and act on.

> [!important] The pattern to recognise
> Any time you think *"I'd love to give this context to Claude, but it lives on the web"* — **Claude in Chrome is the answer.**

### What it unlocks
- **Internal dashboards** — Tableau, Looker, the BI tool with the metric you check every Monday. Claude pulls the numbers, downloads them, and uses them as Cowork context.
- **Vendor portals and customer systems** — the procurement portal with no API, the CRM behind SSO, the support tool where every ticket needs triage. Claude navigates and acts as you would.
- **Web apps behind a login** — anything with a browser interface, including tools your team built, **becomes scriptable**. *"Open the procurement system, find every PO from our top ten suppliers in Q3, and pull the line items into a spreadsheet."*
- **Web research ending in a deliverable** — ten tabs → a brief, without copy-paste.

### Chrome + Cowork together — one conversation, both surfaces
Claude gathers and acts **in the browser**, then takes the results and **builds the deliverable back in Cowork**.

Worked example:
> *"Open the customer health dashboard in Chrome, pull every account showing yellow or red, and for each one, pull the past 30 days of activity from the customer's folder in Drive and recent threads in #customer-success in Slack. Build a one-page summary I can review before my Friday call."*

Claude hands the browser steps to Chrome, takes the data back, pulls supporting context from Drive and Slack, builds the summary in your folder. **One delegation, three sources of context.**

### Watch-outs
> [!warning] You must already be signed in
> **Claude can't sign in to a tool for you.** You log in once in your browser; Claude works **in the session you're already authenticated in**.

> [!warning] Be deliberate about web access
> Like connectors, **Claude sees what you see** — but on the open web that means *anything you have access to*. For sensitive sites, narrow what Claude can act on and review actions before approving.

By default Claude in Chrome **asks before sensitive actions**, and you approve or deny each one.

> [!tip] For my work
> The obvious candidates: **AEMO / NEM dashboards and market data portals**, the **university library** behind SSO, and **Databricks web UI** views that have no connector path. Also the honest caveat from earlier — using Chrome to reach a university system routes *around* a control IT may have deliberately set, so ask rather than assume.

## 10. Claude for Microsoft 365 (Lesson 10)

Claude appears as an **add-in inside Word, Excel, PowerPoint and Outlook**, working on the files and spaces you have open. **Claude lives inside the document.**

### What it does in each app
| App | Capabilities | The strongest move |
|---|---|---|
| **Excel** | Analyse data, write formulas, debug `#REF!` and circular references, run scenario tests **without breaking the model**, build from a template, **cite back to specific cells** | *"Pull the actuals from the Q3 sheet, compare them to the Q3 plan in the same workbook, and write the variance commentary in column F next to each line item."* |
| **PowerPoint** | Read your **slide master, fonts and colour scheme** and build slides that match. Generate **native, editable charts** (not pasted images). Operate on the selected slide | *"Take the analysis I just did in Excel and turn it into a three-slide deck for the QBR, using our deck template."* |
| **Word** | Draft, revise and reformat **in place**. Work with **comments and tracked changes**. Ground the draft in connected sources | *"Draft the executive summary based on the body of this memo and the source data referenced in the appendix."* |
| **Outlook** | Triage mail with context from the rest of your work. Draft replies reflecting prior threads, calendar context, recent decisions | — |

### The cross-app move — one conversation carries context
> [!important] This is what makes M365 + Claude different from any single app
> **You're not just working on one document — you're carrying its context into the next one.**

- **Outlook → Word.** A brief lands in the inbox. *"Open the brief in Word and start the memo from our firm template."* Word launches with the attachment open **and the email thread already loaded in the sidebar**.
- **Word → Excel.** *"Build the market-sizing model behind option 2."* Excel opens, **pulls the assumptions from the brief Claude just read in Word**, builds a multi-tab model with inspectable formulas.
- **Excel → PowerPoint.** *"Turn this into the steering-committee deck in the client template."* Builds in your slide master with native editable charts and the updated numbers.
- **Back to Outlook.** *"Find 30 minutes with the team before Thursday."* The invite drafts with attendees and waits for you to click Send.

### M365 vs Cowork — the rule
| Reach for… | When |
|---|---|
| **Cowork** | The work **pulls from many sources and ends in a deliverable** — a brief from twenty source files, a report from the CRM and three Slack channels, a workflow on a schedule |
| **Claude inside M365** | You're **working in the Office files themselves** — editing in place and carrying context from one app to the next |

> [!tip] Most real work uses both
> Claude builds the first draft of the deck → you open it in PowerPoint and refine with Claude in the slide. Claude pulls data into the model → you open it in Excel and ask Claude to investigate the outlier you spotted.
> **The two surfaces hand off cleanly — and the file is the file in both cases.**

### Setup
Install the add-in for the app you use most (see *Work across Excel, PowerPoint and Word*). **Claude for Outlook is a separate beta with its own listing.** If add-ins are managed by IT — **which they will be at university** — check with them.

> [!tip] Why this is worth trying once
> "The first time you see Claude operating on the document you're staring at, the difference from chat-then-paste lands."

## 11. Working safely (Lesson 11)

Claude always asks before deleting, and in default mode before sending or sharing. **That's the floor.** This is what you bring on top.

### 1. Set up so mistakes can't reach what matters
> [!important] The single highest-leverage move is the folder you point Claude at
> It is **the boundary** for what Claude can read, write and (with confirmation) delete.

- **Dedicated working folder, not a catch-all.** Pointing Claude at Documents, Downloads or Desktop is *"the equivalent of letting a new colleague rummage through every file you have."* Make a folder for the work, move or copy in what's needed, point Claude there.
- **Back up anything irreplaceable first** — old deliverables, contracts that can't be re-issued, anything you'd be sorry to lose. Put a copy somewhere **Cowork can't reach**. Claude won't delete without asking, but *"the cost of clicking through the wrong confirmation is the cost of the file."*
- **Test new workflows on copies.** A scheduled task that'll run every Friday gets its **first run against a copy**. Once you've seen it behave, point it at the live folder.

### 2. Write prompts that leave no room for the wrong action
- **Be specific about destructive verbs.** *"Cut the section"* = remove from view, or delete from the file? *"Update the file"* = rewrite, or add to? If the wrong reading is irrecoverable, say which: **"Remove the section from the draft, but keep the file."** · **"Add a new appendix; don't rewrite the existing sections."**
- **Name the bounds.** *"Only the 3 most recently updated files in this folder."* · *"Only contracts that closed in Q3."* · *"Don't message anyone — draft only."* This narrows the work **and gives you a clear line for spotting drift**.
- **Scheduled tasks draft first.** They run while you're not watching. Until confident, **prompt them to draft for review rather than send on your behalf.**

### 3. The three in-the-moment checks
1. **Read the plan.** It's laid out in the progress tab. Does it make sense? Are the steps in the right order? Is it using the right sources? Redirect if not.
2. **Watch for unexpected patterns.** You needn't validate every command — but if Claude is touching files or sites you didn't mention, or scope is creeping, **stop the task.** *"Something feels off" is a real signal.*
3. **Approve confirmations deliberately.** Stay in **Ask before acting** for anything that sends, posts or shares — **and read the dialog.**

> [!warning] Where mistakes actually come from
> "Most mistakes don't happen because the safeguards failed; they happen because someone **clicked through a confirmation that wasn't quite the action they intended**. The dialog exists because the action matters — treat it that way."

### When Cowork isn't the right tool
- **Regulated workflows needing an audit trail.** Cowork activity **isn't captured in audit logs or data exports**. The Compliance API returns Cowork session transcripts, but **Enterprise only, and in beta**.
- **Anything you wouldn't trust a smart, quick colleague to do unsupervised** — sending the legal doc to a counterparty, posting the public announcement, pushing a customer-facing change. **Claude can prepare; you ship.**
- **Highly sensitive personal data** outside the boundary IT has explicitly approved.

Further reading: [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely).

> [!important] Applied to my work
> **Never point Cowork at the whole Obsidian vault or the whole university drive** — one folder per task.
> **industry partner data and any participant data** sit squarely in the third "not the right tool" category unless university/industry partner have approved the boundary.
> **No audit trail** matters if any of this work ever needs to be reproducible for an ethics or data-governance review — keep the *outputs* and *scripts* in git, which does have a trail.

## 12. Validating skills with evals (Lesson 12)

### Why bother
A skill you built is *"a small product that other people will use"* — worth a test drive before it leaves your desk.

> [!important] The asymmetry that makes evals necessary
> **You** know how to work around your own skill's failures: exactly what to ask, what files to give it, what the answer should look like.
> **A teammate has none of that.** They phrase the request differently, hand it different inputs, hit an **edge case** — an unusual-but-real situation just outside what the skill was designed for. That's where skills stumble, **and the person using it won't know why.**

> [!tip] Don't let the word intimidate
> "An eval is just a **try-out**: a realistic request goes in, you look at what comes out, and you tell Claude what to fix. No code, no test scripts — **just your judgment about whether the result is good enough to put your name on.**"

### How the eval system works
`skill-creator` walks you through evals as part of building a skill:
1. It generates **two or more realistic prompts** someone might use with your skill.
2. For each, it produces a **pair of outputs** — one **with** the skill, one **without**.

> [!important] The without-skill output is the whole point
> It's the **comparison point**. The question isn't *"is this output okay?"* but **"is this better than what Claude would have done on its own?"** A skill that doesn't beat the baseline isn't earning its context.

3. **Review each pair, give feedback in plain English** on the review page. Two questions:
   - *Is the skill version the one I'd use?* If yes — **note what made it better** so the skill keeps doing it.
   - *If not, what's missing or off?* **Be specific.** "The tone is too formal" or "it skipped the executive summary" gives Claude something to act on. **"This isn't quite right" doesn't.**
4. Submit → **Claude revises the skill based on your feedback.**

### Iterating
**Your feedback is the fix.** Claude rewrites instructions, adjusts examples, tightens what it asks for; re-run the same prompts to see if the change stuck.

> [!tip] Change one thing at a time
> If round one showed the skill was too wordy *and* missing a section, **fix the one that matters more, re-run, then come back.** That way you can tell what actually moved the needle.

**It's a loop, not a one-time gate.** Most skills are ready after one or two rounds.

> [!important] The shipping bar
> **Not perfect evals.** It's that *"the cases you care about pass meaningfully better than the baseline, and that you've named the cases you don't yet handle."*
> And if outputs look great on the first pass — **you're done.** "Evals aren't a hoop to jump through — they're there for when you need confidence, not ceremony."

### The worked example — what "good" looks like
A meeting-recap skill judged against **explicit house rules**: leads with decisions · every action item has an owner **and a date** · open questions called out · under 150 words. With-skill scored 4/4; without-skill 1/4 — readable prose, but owners without dates, no decisions up front, the open question buried.

> [!tip] The transferable trick
> **Write the house rules as a checklist first.** That turns "is this good?" — unanswerable — into a countable score, which is what makes a side-by-side comparison decisive rather than a matter of taste. Same discipline as defining success criteria in a plan (Claude Code 101 §10).

## 13. Sharing what you build (Lesson 13)

The arc: skills start as **someone's personal way of working**, survive evals, hold up on **more than one person's** use cases — *then* they're worth bundling into a plugin and distributing.

### Distribution — a hand-off, not a setup
Inside a larger organisation, sharing goes through the **private marketplace**: a catalog of company-approved plugins an **admin** manages. You bring the plugin to whoever owns it — team lead, enablement/ops, or IT — and **they publish it**, choosing how it lands:

| Install level | Behaviour | Use for |
|---|---|---|
| **Available** | Appears in the company Directory; people install if they want it | **Most team plugins** |
| **Installed by default** | Already on when teammates open Cowork; they can switch it off | Broadly useful workflows |
| **Required** | Installed and stays on | **Compliance or must-run-the-same-way work** |
| **Hidden** | In the marketplace but not shown in the Directory | Staging or restricted rollouts |

From a teammate's seat it appears in their Directory **labelled as coming from your company**, alongside the public Anthropic ones. They can use it and turn it off (unless required), **but they can't edit it — updates flow from whoever maintains it.**

> [!important] If the marketplace isn't live yet
> The lesson's own reflection: *"If you don't know who could get a plugin onto the marketplace — that's your real next step."* Finding the owner is the blocker, not the building.

### Four habits that stop a shared plugin going stale
1. **One owner.** A named person who reviews changes, **runs the evals after edits**, and decides when to update or retire.
2. **Evals before every publish.** *"Treat the eval loop as the gate — if the cases you care about don't hold up after a change, don't push it to everyone."*
3. **Name specifically.** `meeting-prep` collides with three other meeting-preps across the org. `sales-customer-renewal-prep` doesn't. (Same rule as skill naming and subagent naming — specificity prevents shadowing.)
4. **Set a review rhythm.** **Quarterly** is a reasonable start: what's installed, what's actually used, what's gone stale. **Retire what nobody runs**, amend where people have found improvements.

> [!tip] For me
> No org marketplace applies — I'm on a personal plan. But the habits still transfer to sharing with the **industry partner team or a future student** via a repo: one owner (me), evals before I hand anything over, specific names, and a periodic cull of what I no longer run.
> The realistic version of "distribution" here is **committing skills into the project repo** so anyone who clones it gets them (Intro to Agent Skills §5).

## 14. Wrap up (Lesson 14)

### The arc
| Module | What it gave |
|---|---|
| **1. Meet Cowork** | What Cowork is, how it differs from Chat and Code, the work it's built for, the first real task |
| **2. Make Cowork yours** | Global instructions, projects, skills, plugins — **how much more capable it becomes when it knows what you know, has access to what you have access to, and works the way your team does** |
| **3. Use Claude wherever you work** | Claude in Chrome; Word, Excel, PowerPoint, Outlook via M365 |
| **4. Sharing and safety** | Working with autonomy responsibly, validating what you build, turning personal workflows into team infrastructure |

> [!important] The throughline
> **Cowork goes beyond chat to let you delegate real work.** Everything else in the course builds on that.

### Pick one this week
- **Set up memory** — a five-sentence global instructions block, or a project for a stream of work you're already in.
- **Schedule a task, or run Cowork in the cloud** — put a recurring deliverable on a cadence, or enable cloud so the next off-hours idea can be handed off from your phone.
- **Install a plugin** — Customize → Plugins, closest to your role, run it against **this week's** version of your work.
- **Try Claude in Chrome or M365** — whichever surface holds most of your real work.
- **Share something you built** — a use case, a workflow, a skill. *"You could be the unlock they need."*

### Going deeper (courses to consider)
- **AI Fluency: Framework & Foundations** — prompting, evaluating output, knowing when AI is and isn't the right tool.
- **AI Capabilities and Limitations** — what generative AI can do across modalities and surfaces.
- **Claude 101** — already done ✅
- **Claude use-case library** — filter to Cowork for ideas on what to delegate next.

> [!tip] My next move, per the setup list
> Phase 0: **global instructions + one real working folder + the folder-brief exercise.** That's the "set up memory" option and it takes about 30 minutes.

---

**Course complete.** ✅ Claude 101 · Claude Code 101 · Intro to Agent Skills · Intro to Subagents · Introduction to Claude Cowork.

## 15. Open Questions

_(to be filled)_
