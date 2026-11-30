---
title: Claude 101
tags:
  - claude
  - course
  - ai
type: reference
source: https://academy.claude.com/courses/claude-101
created: 2026-08-29
updated: 2026-08-29
---

# Claude 101

> [!info] Purpose
> Running reference note for the Claude Academy **Claude 101** course — merged Q&A answers and reading summaries, organised by topic rather than by date.

## 1. Fundamentals

### What Claude is
Claude is an AI assistant positioned as a *thinking partner*, not a search box. The dividing line in the course's sorting exercise: a search box answers a **question** (exchange rate, definition, date maths); Claude handles a **situation** — one where your draft, your deck, your read on the customer is part of the answer.

Guided by Constitutional AI: trained against a set of principles so it avoids toxic or discriminatory output, refuses help with illegal or unethical activity, and behaves transparently. Practical upshot is **steerability** — it takes direction on tone, personality and behaviour, so you reach the output you want with less wrestling.

Core strengths: writing and content creation, research and analysis, coding, problem-solving and reasoning (including Thinking — reasoning step by step before answering), and learning (Learning mode guides your reasoning instead of handing over answers).

### The Claude app
Claude.ai plus the desktop and mobile apps — the primary chat surface, and the focus of this course. Conversations, Projects, memory and preferences sync across devices when signed in. Same underlying model as the other surfaces; only the interface differs. Available on every plan (Free, Pro, Max, Team, Enterprise).

### Ways to access Claude
| Surface | Built for | Plans | On Max? |
|---|---|---|---|
| **Claude.ai** / desktop / mobile | Conversation, writing, research, analysis, file creation | All | Yes |
| **Claude Code** | Agentic coding — edits files, runs commands, makes commits | Pro, Max, Team, Enterprise | Yes |
| **Claude Design** | Designs, prototypes, slides, one-pagers. Applies team design systems; imports from prompts, images, docs; inline commenting; exports to Canva/PDF/PPTX/HTML; hands off to Claude Code | Pro, Max, Team, Enterprise | Yes |
| **Claude for Microsoft 365** | Sidebar add-ins in Excel, PowerPoint, Word, Outlook; reads and writes the **open** file, carries context across apps | Pro, Max, Team, Enterprise | Yes |
| **Claude in Chrome** | Browser extension — reads, clicks, navigates and fills forms in your logged-in Chrome session | All paid plans | Yes |
| **Claude Tag** (Slack) | Tag @Claude into a channel to take on real work with the org's tools and shared context; also DMs and an AI-assistant panel in Slack's header | **Team & Enterprise only (beta)** | **No** |

> [!warning] The one gap on Max
> **Claude Tag is Team/Enterprise only.** Everything else — Design, M365 add-ins, Chrome, Code — is included with Max at standard subscription limits.
> Claude Tag billing nuance: channel work uses the *organisation's* identity and tools and bills the org; DMs use your personal Claude account.

Sources: [What is Claude Tag](https://support.claude.com/en/articles/15594475-what-is-claude-tag), [Introducing Claude Design](https://www.anthropic.com/news/claude-design-anthropic-labs), [Work across M365 apps](https://claude.com/docs/office-agents/work-across-apps) — checked 2026-08-29.

### When to reach for each surface

**Claude Code** — runs in terminal, IDE, browser, or Slack. Build a feature by describing it in plain English and have Claude write code, run tests and commit; debug by pasting an error and letting it trace the codebase; navigate an unfamiliar repo by asking how the parts fit; automate the tedium (lint fixes, merge conflicts, release notes). Right when you'd rather stay in the terminal than switch interfaces.

**Claude Cowork** — complex multi-step tasks: research briefs, document creation, file organisation, data analysis. Desktop, plus web and mobile in beta on eligible plans.

**Claude Tag** (Slack) — draft replies, summarise long threads, break down complex discussions without leaving Slack; pull relevant conversations and shared docs for meeting prep; understand ongoing projects from channel history when onboarding; hand a bug report straight to a Claude Code session using the thread as context.

**Claude Design** — brief, sketch or reference screenshot → working UI prototype without writing code; generate and compare several design directions fast; iterate by describing the change rather than editing markup; produce handoffs that already match the team's design system.

**Claude for Excel** — understand how formulas and calculation flows work across a multi-tab workbook; update assumptions while preserving formula dependencies; debug `#REF!`, `#VALUE!` and circular references back to source; populate templates with correct formula structure; build pivot tables and charts.

**Claude for PowerPoint** — outline/document/notes → first-draft deck keeping your template and brand styling; tighten slide copy, add speaker notes, adjust tone; restructure a deck (reorder, split dense slides, merge overlapping ones); apply consistent formatting across every slide; suggest layout or chart type for a given point.

**Claude for Word** — outline or rough notes → structured first draft in your template; revise a section for tone or structure in place; work through reviewer comments and tracked changes; ground claims in connected source material.

**Claude for Outlook** — triage mail, draft replies using context from related threads and your calendar, turn a long chain into a summary or a list of next steps. **In beta and installed separately** from the other M365 add-ins.

**Claude in Chrome** — summarise articles and papers while browsing; draft email replies; automate repetitive forms; test site features or walk multi-step workflows without clicking each step; keep context across tabs, which is what makes it good for niche internal tools, CRMs and dashboards.

> [!warning] Claude in Chrome is in public beta
> Recommended for **low-risk tasks on trusted websites**. It asks permission before high-risk actions (purchasing, sharing personal data), and financial-services and adult sites are blocked by default.

> [!tip] The through-line
> Same intelligence, different place of work. The choice is always "where does this work already live?" — codebase, Slack thread, open workbook, browser tab, or a folder of files.

## 2. Prompting

### The three-part prompt (set stage → define task → specify rules)
Talk to Claude like a coworker: naturally, concisely, conversationally. Before a serious prompt, cover three things:

1. **Set the stage** — your role, your objective, context about the work Claude should know.
2. **Define the task** — the action you want: write, analyse, build, research.
3. **Specify rules** — style, tone, format, length, and any examples attached.

> [!example] Worked example (course)
> *"I'm the marketing lead at an indie streaming startup, and we're preparing an investor pitch deck for Series A investors."* → **stage**
> *"Research the current state of the independent film streaming market and identify key trends, competitor positioning, and growth opportunities."* → **task**
> *"Use current web research with citations and structure it as a professional report of up to 5 pages, with an executive summary, market analysis, competitive landscape, and growth opportunities."* → **rules**

> [!tip] Where this pays off most
> The three-part structure matters most in **Cowork and Claude Code**, where Claude acts on files and runs multi-step work — a vague prompt there costs real time, not just a rewrite. In quick chat you can be looser.
> Adapted from the 4D Framework for AI Fluency (Delegation, Description, Discernment, Diligence).

### Context is the lever
More context is generally better output. Ways to supply it:
- **File uploads** — PDF, DOCX, CSV, TXT, PNG/JPEG. Claude reads visual elements too (charts, graphics inside PDFs). Summarise a doc, spot trends in a spreadsheet, explain or debug uploaded code.
- **Tools menu** — toggle web search or connected sources (e.g. Google Drive); Claude pulls them as needed.
- **Personal preferences** — Settings > General > "What personal preferences should Claude consider?" applies to every conversation.
- **Memory** — automatically retains role, preferences, past decisions, working style across chats. Reviewable and editable in Settings; syncs across devices.
- **Skills** — reusable instruction sets encoding your formats, processes and expertise; applied automatically when relevant.

### Iterating
Conversations are meant to be chained, not one-shot. Ask follow-ups ("expand point 2", "more concise"), give feedback on tone, or redirect when it drifts. The pencil icon edits and resubmits your own message — better than piling on a correction, because it keeps the context clean. If it has gone badly off, start a fresh chat rather than fighting the accumulated context.

### Choosing model vs effort level
**Model tier = the ceiling of capability. Effort = how much of that ceiling gets spent.** Effort (low / medium / high / xhigh / max) changes token spend, tool calls and depth of thinking *without changing models*; high is the default.

Opus-medium and Sonnet-high sit at roughly similar cost and latency, so pick by diagnosing the failure:

| Symptom of the cheap attempt | Diagnosis | Fix |
|---|---|---|
| Rushed, missed an edge case, stopped exploring early | Thoroughness failure | More effort → **Sonnet high** |
| Thorough but wrong-headed; misread an ambiguous spec; lost the thread of a long multi-step plan | Capability failure | Bigger model → **Opus** |

Effort buys more passes over the same reasoning ability; the model buys the ability itself. Anthropic's guidance: tune effort within a model first, change tier only when evals show the smaller model has topped out.

> [!tip] Practical default
> **Sonnet for everyday work** — it is the recommended default, balancing capability and cost. Extended thinking off for simple questions (it adds latency for no gain). Escalate to thinking or to Opus only when the task is genuinely complex: multi-step analysis, ambiguous framing, judgement-heavy writing.
> For me: Sonnet-high for PySpark/DAX, refactors, deterministic debugging. Opus for ambiguous research framing — model architecture choices for load forecasting, methodology review, writing where the judgement is the deliverable.

Sources: [Effort parameter docs](https://platform.claude.com/docs/en/build-with-claude/effort), [Claude Code effort levels](https://www.mindstudio.ai/blog/claude-code-effort-levels-explained) — checked 2026-08-29.

## 3. Getting better results (discernment & evals)

> [!important] The three habits that fix most bad outputs
> 1. **Be precise about what you need.** Vagueness in, vagueness out. "Make it shorter" works; "cut the first two paragraphs and make the conclusion action-oriented" works far better.
> 2. **Feed more context — especially past outputs you were happy with.** Showing a previous email, report or chart you liked teaches format, tone and depth in one move. Show, don't just tell.
> 3. **Test it against something you already know the answer to.** Ask Claude to reproduce an analysis you've already done by hand, then compare. That's how you learn what to trust it with.

### Common failures and their fixes

| Symptom | What's happening | Fix |
|---|---|---|
| Too generic | Not enough context about your situation | Add audience, role, constraints. "Write an email about the delay" → "Write to our enterprise client explaining the integration slips two weeks; second delay; professional but apologetic." |
| Too long / too short | Claude is guessing at length | State it: "two paragraphs", "under 100 words", "comprehensive — length isn't a concern". |
| Wrong format | It understood *what*, not *how* | Give an example of the format, or describe the structure: "bullet points with bold headers per section". |
| Confident but wrong | Plausible fabrication, worst on specific facts and niche topics | Verify key facts independently for high-stakes work; ask for sources or a confidence level; enable web search to ground it. |
| Wrong tone | Defaults to helpful-professional | Describe it plainly, or paste a sample of writing in the voice you want. |

### The iteration mindset
The first prompt is the start of a conversation, not a one-shot request. Treat first drafts as starting points, give **specific** feedback rather than directional feedback, and know when to start fresh — a chat that has gone off track is often faster to abandon than to redirect, because the bad context keeps pulling on every later turn.

### AI Fluency — the 4D framework
Developed by Prof. Rick Dakan (Ringling) and Prof. Joseph Feller (University College Cork). Four competencies:

- **Delegation** — deciding what the human does, what the AI does, how to split it. Requires knowing your goal *and* the model's real capabilities.
- **Description** — communicating with the system: defining outputs, guiding process, specifying behaviour. (The stage/task/rules structure in §2 is Description.)
- **Discernment** — critically evaluating outputs, processes and behaviour: quality, accuracy, appropriateness.
- **Diligence** — using it responsibly: transparency about AI's role, and accountability for the final work.

### Evals — validating Claude on your own tasks
An eval is just a systematic test of Claude on the tasks *you* actually do. Cheap version, no infrastructure needed:

1. **Gather 5–10 examples** of a recurring task you've already done — emails, reports, analyses.
2. **Write prompts** that should produce something similar, including the context you'd naturally have.
3. **Compare** Claude's output to your known-good original. Does it capture the key information? Is tone and style right? What's missing?
4. **Refine** — adjust the prompt, add examples of what good looks like, or mark where human review is non-negotiable.

### The delegation–diligence loop (worked example)
Rio, a program director, spends hours each quarter correlating attendance with employment outcomes. He wants to keep the *interpretation* and delegate the cleaning and formula work. To test whether that's safe, he uses **last quarter's raw messy data — where he already knows the right answer.**

- First pass: Claude gets the attendance/placement correlation right but misses the combined housing-assistance programme effect.
- He refines the description — "pay special attention to programme type" — and Claude catches it. **Note for future prompts: always specify programme type.**
- He pushes harder: analyse by enrolment date. Claude doesn't have enrolment data and starts inferring it. **Note: that's a capability/data gap — supply enrolment dates or don't delegate cohort analysis.**

Outcome: a tested, reusable approach plus explicit notes on what context he must supply and what he must still do himself. The generalisable framework:

> Identify a specific task → be precise about what you need → find past data where you already know the answer → reproduce it with Claude → evaluate gaps → refine → retest. If it matches after a few rounds, delegate with confidence. If it never matches, you've learned this isn't a task to delegate.

> [!warning] Validation ≠ absolution
> Validation builds confidence but doesn't remove responsibility. You still check the numbers make sense, own the final output, and are transparent about AI's role.

Applies to any analytical task: budget forecasting, survey synthesis, outcome tracking — and directly to load forecasting work, where a known past forecast period is a ready-made test case.

## 4. Projects & Context

### What a project is
A self-contained workspace with its own chat history, knowledge base and instructions. Reach for one when the work is **ongoing rather than one-off**: you have reference material you'll use repeatedly, consistent requirements for how Claude should respond, or teammates who need the same shared foundation.

**Isolation rule:** project knowledge is scoped to that project — it is not used in other projects. And within a project, context is *not* shared between separate chats unless the information lives in the knowledge base. The knowledge base is the only persistent layer; individual chats are not.

### Setting one up (three steps)
1. **Create** — Projects in the sidebar (or claude.ai/projects) → + New Project. Descriptive name ("Q4 Marketing Campaign"). The description is for you and your teammates; **Claude doesn't read it**. Set visibility: private, or shared with your organisation.
2. **Instructions** — how Claude should behave in every chat here. Cover: context about the work, process ("first consider a blog structure that will entice this audience, then write the draft"), tone and style, and hard requirements ("always include a call-to-action"). Save instructions. These stack with your global user preferences.
3. **Knowledge base** — files menu on the right, "+" to add. PDF, DOCX, CSV, TXT, HTML and more; or connect a **Google Drive folder** to link documents directly. Upload reference docs (brand/style guides, templates), background material, examples of work to emulate, and technical specs.

> [!tip] Instructions can automate, not just style
> "When I upload a meeting transcript, create a structured summary using this template." Treat instructions as programming Claude's default behaviour for this project.

### RAG — how large knowledge bases scale
When project knowledge approaches the context window limit, Claude stops loading everything at once and instead **searches the files and retrieves only the relevant parts**. Expands capacity by up to ~10x while holding response quality. There's a visual indicator when RAG mode is on; the experience otherwise feels the same.

Implication for file naming: under RAG, Claude relies on **filenames** and file proximity to find the right document. `Q4-2025-Sales-Report.pdf` retrieves; `document1.pdf` doesn't. You can also point it directly — "based on our Q3 report, what were the top customer concerns?"

### Sharing (Team & Enterprise)
Three permission levels: **Can view** (read contents, chat, no changes), **Can edit** (modify instructions, update knowledge, manage members), **Owner** (everything, including who sees it — specific people or everyone at the organisation). Share via the "Share project" button; recipients get an email and find it under "Shared with me". Chats can be made public so teammates can build on your work.

### One-off files
Need a document for a single conversation? Upload it **in the chat** rather than the knowledge base — it stays separate and doesn't clutter the project's permanent context.

### Best practices
Start focused and expand rather than building one project for everything. Keep the knowledge base current — stale documents produce stale answers. Be specific in instructions; vague instructions give inconsistent results. Name files descriptively and group related ones.

### Example projects
Product launch (specs, competitive analysis, messaging) · research support (synthesising sources, drafting reports) · client account hub (brand guidelines, past deliverables, tone matching) · event planning · job description generator · course development · **personal finance and budget planning** (spending patterns, calculations, goals) · **home renovation** (design ideas, budget maths, decision log).

### Tokens, input/output, and the context window
A **token** is the unit of text the model reads and writes — roughly 0.75 of an English word.

- **Input tokens** — everything sent *to* the model on a turn: your message, the entire prior conversation, the system prompt, uploaded files, tool results.
- **Output tokens** — everything Claude generates back. On the API these cost ~5x input (e.g. Opus 5: $5 input / $25 output per million tokens).
- **Context window** — the ceiling on how much input + output can be held at once. Not a bucket you spend; a capacity you fit inside.

> [!important] The mental model that matters
> The full conversation is resent as input on **every** turn. So a long chat gets progressively more expensive and eventually hits the ceiling. Start a fresh conversation, or use a Project, rather than letting one thread sprawl.

Context window sizes: **200K tokens** standard (~500 pages of text), **500K** on Enterprise's default model, up to **1M** on Pro/Max/Team/Enterprise with supported models.

## 5. Artifacts

### What they are
Standalone, interactive outputs rendered in a dedicated window beside the chat, rather than a wall of code or text buried in the conversation. You see the thing working, and can edit, copy, download or share it.

Claude creates one automatically when content is **significant and self-contained** (roughly 15+ lines), **likely to be edited, iterated on or reused**, **stands on its own** without the surrounding conversation, and is something you'll **reference later**. If it answers in chat when you expected an artifact, just say "create that as an artifact".

### Types
| Type | Use for |
|---|---|
| Documents (markdown / plain text) | Meeting notes, reports, project plans, blog posts — text-heavy things you'll export or keep editing |
| Code snippets | Working code in any language; view, copy, download |
| HTML pages | Full single-file pages (HTML+CSS+JS): landing pages, forms, demos, prototypes |
| SVG images | Logos, icons, illustrations — rendered live |
| Mermaid diagrams | Flowcharts, sequence diagrams, Gantt, org charts |
| React components | Real interactive logic — calculators, dashboards, games, data viz. Not mockups |

> [!warning] Not artifacts
> **Word, Excel, PowerPoint and PDF** come from a separate file-creation capability and are returned as downloadable files, not artifacts. Different mechanism, different output.

### Working with them
Toggle between preview and underlying code, copy, or download to disk.

### Sharing and publishing
- **Copy / download** — buttons bottom-right of the artifact window.
- **Share internally** (Team & Enterprise) — stays inside the organisation, requires team authentication.
- **Publish publicly** (Free, Pro, Max) — Share/Publish button top-right. Only the **selected version** becomes public; your chat stays private. Anyone with the link can view and interact without a Claude account. Not indexed by search engines. Unpublish any time by removing public access.

> [!warning] Publishing is genuinely public
> A published link works for anyone who has it. No account needed. Don't publish anything with client, participant or unpublished research data in it.

### Tips
Be specific about the *behaviour*, not just the object — "a monthly budget tracker where I input expenses by category, see a pie-chart breakdown, and get a warning when I'm over budget" beats "a budget tracker". Describe the end user, since a flowchart for new employees differs from one for the engineering team. Iterate one change at a time so you can tell what broke.

Obvious fits for my work: a Mermaid diagram of a forecasting pipeline, a React artifact to sanity-check a metric interactively, or a reusable project-brief template.

## 6. Skills

### What they are
Folders of instructions, scripts and resources Claude loads **dynamically** when relevant. Expertise packages: they teach Claude how to do a specific task the same way every time. The docx/xlsx/pptx/pdf file creation you've already used is Skills running behind the scenes.

Two categories:
- **Anthropic Skills** — built and maintained by Anthropic (Excel, Word, PowerPoint, PDF). Invoked automatically; nothing to do.
- **Custom Skills** — yours or your organisation's, for specialised workflows: brand guidelines applied to decks, a quarterly variance methodology, a compliance checklist.

### Enabling
Settings > Capabilities → **Code execution and file creation** must be on (Skills need the sandboxed compute), then toggle individual skills in the Skills section. Available on all plans. Enterprise: Owners must enable code execution *and* Skills in Admin settings first. Team: on by default. Manage and edit them under the **Customize** tab in the left sidebar.

### In practice
You don't invoke them; Claude selects automatically. "Create an Excel spreadsheet tracking monthly expenses with formulas for totals" or "turn these meeting notes into a PowerPoint" triggers one. You'll see the skill named in Claude's chain of thought. Output is a downloadable file, saveable to Google Drive.

Claude can also work on **your uploaded files** — .xlsx, .pptx, .docx, .pdf — producing analyses, slides, redlines. Note: **in Chat, Claude creates a new version rather than editing the original in place.** May need "Allow limited network access" toggled on.

### Creating a custom skill
Do it by conversation, not by hand-writing files:
1. New chat: "I want to create a skill for writing quarterly business reviews."
2. Answer Claude's interview — what should it do, what does good output look like, when would you use it.
3. Upload reference material — templates, style guides, examples of work you're proud of.
4. Save. Claude generates the structured skill file; it then appears alongside the built-ins and fires automatically.

Iterate by asking Claude to edit the skill; it updates the files.

> [!warning] Security
> Skills can contain executable code. Only install custom skills from trusted sources, and review the contents of anything external before use. Anthropic's built-ins are tested and maintained. Custom skills you upload are private to your account.

### Skills vs Projects — the what and the how
| | Projects | Skills |
|---|---|---|
| Purpose | **Store knowledge** Claude references | **Define processes** Claude executes |
| Best for | Long-term context, reference material, team collaboration | Repeatable workflows, multi-step tasks, consistent methodology |
| Example | Customer hub, research buddy | Brand/legal guidelines, blog drafting, PDF creation |
| Persistence | Available across all chats in the project | Applied when the skill is invoked |

They compose: a "customer call prep" skill can pull from profiles in a project's knowledge base. **Project = the what. Skill = the how.**

### Skills worth building for my work
Test: would I otherwise re-explain the same procedure?
1. **Obsidian vault skill** — folder taxonomy, frontmatter fields, heading conventions, no wikilinks. Highest value; makes note-taking preferences permanent instead of re-taught by correction.
2. **CFA L3 answer skill** — Schweser/CFAI sources only, exam format (direct answer + brief justification), command-word discipline (justify vs discuss vs calculate), constructed-response structure.
3. **Databricks house style** — plan and five clarifying questions before code, minimal rows, commented, PySpark/SQL idioms, cluster and table conventions.
4. **Forecast evaluation skill** — standard backtest protocol: horizons, train/test splits, MAPE and pinball loss, baselines, plot conventions. Protects against inconsistent results across chapters.
5. **Thesis / academic writing skill** — citation style, Zotero handling, chapter structure, supervisor-acceptable voice.

### Editing vault notes: Chat + Drive connector vs Cowork
> [!important] The Google Drive connector cannot edit file contents in place.
> As of 2026 its write actions are **share, move, trash, and saving a Claude-generated file back to Drive** — i.e. creating a *new* file, not patching an existing one. Approval is required by default for share/move/trash.

So: **Chat + Drive connector** = read the note, regenerate the whole thing, save a new copy. Fine for reading and drafting; a poor editing loop, and it breeds duplicates in the vault.
**Cowork** = real file access to the folder, edits in place. (Caveat: `G:` is a Google Drive virtual drive and doesn't mount as a normal folder, so the file gets round-tripped by stage-and-commit — same result, slight overhead.)

**Cost:** same plan usage pool, but Cowork is more expensive per task — agentic turns mean tool calls, file reads, plans, verification, all tokens. Chat asking one question is the cheapest thing available.

> [!tip] Rule
> Chat for questions and drafting. Cowork when the deliverable is a **file that must land in a specific place** — which the vault is. Editing a note in Chat isn't actually cheaper once you count re-uploading and pasting back.

Sources: [Workspace connectors, Aug 2026](https://explainx.ai/blog/claude-gmail-drive-workspace-connectors-august-2026), [Claude + Google Drive capabilities](https://www.usecarly.com/blog/claude-google-drive-integration/) — checked 2026-08-29.

## 7. Tools, MCP & Connectors

### What connectors are
Connectors give Claude access to the tools, data and context you already use, so you don't start every conversation from scratch. Depending on the connector and the permissions granted, Claude can search files, retrieve documents, analyse data, create content, update records and execute actions — from inside the conversation.

**MCP (Model Context Protocol)** is the open standard underneath — "USB-C for AI": one consistent interface, so anyone can build a connector for any tool and it works with Claude.

Two types:
- **Web connectors** — cloud services (Google Drive, Gmail, Notion, Slack, Asana, Linear, Stripe…).
- **Desktop extensions** — run locally through the desktop app: local file access, browser control, native application integration.

Directory at claude.ai/directory, or **+** button (lower left of chat) → Connectors. Setup: find → Connect → authenticate with your own credentials → review and grant permissions → test ("can you access my X?").

> [!tip] The directory lists connectors, not apps
> One entry can cover several tools — Atlassian Rovo reaches both Jira and Confluence, so search "Atlassian", not "Jira". No entry? Add it as a custom connector.

### Security
**Scoped access** — permissions are specific and individually toggleable. **Claude sees what you see** — connecting your work email gives access to your inbox, not your CEO's. **Revocable any time**, from Claude's settings or the third party's security settings. Same caution as skills: only install connectors from trusted sources.

### Browser control vs native application integration
Two different things that both appear under desktop extensions:
- **Browser control** = Claude in Chrome. Drives web pages in your logged-in session — clicking, typing, forms. Works with any website; brittle because it's UI-level.
- **Native application integration** = the app vendor ships an MCP server that talks to the application's **own API**. Claude calls real functions, not pixels. Figma is the example.

Implication: Claude can't drive AutoCAD unless someone builds an AutoCAD MCP server. And PowerPoint isn't "controlled" generically — it has a purpose-built add-in.

### Connector availability (checked 2026-08-29)
| Tool | Status |
|---|---|
| Teams, Outlook, SharePoint, OneDrive | **Microsoft 365** connector — search/read oriented (outlook_email_search, outlook_calendar_search, chat_message_search, sharepoint_search). Not currently installed on my account |
| WhatsApp | **No connector.** Meta doesn't expose a personal-account API — unlikely to appear |
| Zotero | No connector |
| Anki | No connector |
| Obsidian | No connector — and doesn't need one (see below) |

### Office files — which path, and what it costs
Three routes, not equal:

| Route | Best for | Cost / reliability |
|---|---|---|
| **Claude for M365 add-ins** (Excel, PowerPoint, Word, Outlook) | Refining a file that already exists **and is open**. Reads/writes the live file in place; carries context between apps; Skills apply inside each app | Cheapest and most reliable |
| **Cowork + pptx/xlsx/docx skills** | Generating a file from scratch, or batch-processing many files. Saves straight into the folder | More tokens than the add-in, far fewer than computer use |
| **Computer use** | Last resort — no connector, no API | Slowest, most expensive, needs retries |

> [!tip] Decision rule (same for PPT, Excel, Word)
> Build new or batch → **Cowork**. Refine an existing open file → **add-in**. Nothing else works → **computer use**.

M365 add-in details: paid plans only (Pro, Max, Team, Enterprise); install each add-in from Microsoft AppSource; enable "Let Claude work across files" per add-in (on by default for Pro/Max, off for Team/Enterprise); toggle is per-device.

> [!warning] M365 add-in limitations
> Only reads/writes files **currently open** — cannot create, open, close or switch files. Add-in activity is **not** included in Enterprise audit logs, the Compliance API, or data exports, and doesn't inherit custom retention settings. Chat history stored locally in the browser.

### Zapier — does it still add value?
A workflow automation platform: ~8,000 apps, 30,000+ actions.

Still valuable for:
- **Long-tail apps** with no native Claude connector.
- **Triggers** — event-driven automation (new lead arrives → act). Claude's connectors are conversation-initiated; Cowork scheduled tasks cover recurring work but not events.

Against it: Zapier MCP costs **2 tasks per tool call** on top of the Claude subscription (free tier's 100 tasks ≈ 50 calls/month), and Zapier MCP itself is *also* conversation-initiated — real triggers still mean building classic Zaps.

> [!tip] Verdict
> If a native connector exists, use it — cheaper and more reliable. Reach for Zapier only for apps Claude can't reach, or when you genuinely need event triggers.

### Zotero, Anki, Obsidian — the practical routes
Neither Zotero nor Anki needs a connector:
- **Zotero** — export a Better BibTeX `.bib` and point Cowork at it, or let Cowork read the SQLite database directly. Cheaper and more robust than any integration.
- **Anki** — have Claude generate a CSV for import. AnkiConnect (local HTTP add-on) is the automated route if ever needed.
- **Obsidian** — a vault is just markdown files on disk, so **folder access in Cowork *is* the native integration.** No plugin required.

> [!warning] G: drive gotcha
> `<local path removed>` is a Google Drive virtual drive and won't mount as a normal folder in Cowork, so notes get round-tripped (stage → edit → commit) rather than edited directly. Pointing Cowork at a real local path, or a locally-synced mirror of the vault, makes edits faster and cheaper.

Sources: [Work across M365 apps](https://claude.com/docs/office-agents/work-across-apps), [Claude + Zapier in 2026](https://www.usecarly.com/blog/claude-zapier-integration/) — checked 2026-08-29.

## 8. Research

### What it is
Research turns Claude from a conversational assistant into a **systematic investigator**. It's agentic: rather than one lookup, Claude runs many searches that build on each other, deciding what to investigate next from what it has already found — pursuing leads, filling gaps, without you directing each step. It draws on the web *and* your connected integrations, then synthesises one report with citations on every claim.

Enable via **+** (bottom left of chat) → Research. **Web search must be on** for it to work — same menu.

### How it works
1. **Plans** — with Thinking, breaks the request down, identifies what's needed, plans the angles before searching.
2. **Searches** — many searches in parallel, sometimes across hundreds of sources, each informed by the last.
3. **Synthesises** — compiles web + integration findings into an organised report.
4. **Cites** — every claim links back to its source.

Expect **minutes, not seconds** — that work isn't instant.

### Choosing the right mode
| Use | When |
|---|---|
| **Research** | Comprehensive reports from multiple sources; comparative analysis (vendors, competitors); investigations that would take hours manually; anything needing verifiable citations |
| **Web search** | A quick specific fact; one or two sources will do; speed beats comprehensiveness |
| **Thinking** | Deep reasoning that needs no external information — maths, debugging, logical analysis |
| **Enterprise search** | Answers from your organisation's internal knowledge — documents, Slack, email, meeting notes; company-specific rather than public-web questions |

### Writing a good Research prompt
A run takes minutes, so prompt effort pays off.

- **Be specific about the goal.** "Tell me about the EV market" → "Analyse the electric vehicle battery market — key players, technology trends, and supply chain challenges that might affect investment decisions."
- **Specify the structure.** Claude organises findings around the sections you name: "Compare venue options including location and accessibility, meeting space, catering, and pricing."
- **Include constraints** — budget, timeline, geography.
- **Ask Claude to help write the prompt** before you enable Research.

### With connected integrations
Research gets stronger with Google Workspace or similar connected — it pulls email, calendar and documents alongside web sources. Steer it explicitly: "pull relevant context from my Google Drive", "include insights from my recent emails on this topic".

Examples: summarise what's been discussed about a project across email and Slack, then research industry best practice; review next week's calendar and research each company being met; find internal pricing docs and compare to competitor positioning.

> [!tip] For my work
> Research is the right mode for literature scans, comparing forecasting method families, or vendor/tool evaluations — anywhere I'd otherwise spend an afternoon with twenty tabs open. Ordinary web search stays right for a single figure or definition. **Note:** Lesson 9 (Enterprise Search) not covered — Team/Enterprise feature, not on my plan.

## 9. Agents & Automation

### The three shapes of work on the desktop
Don't pick a tab first — notice what shape the work is, and the tab follows.

| You're about to… | Shape | Where it lives |
|---|---|---|
| Ask, brainstorm, draft, think something through turn by turn | **Working with Claude** | **Chat** — quick entry (double-tap Option on Mac), dictation, screenshots, window sharing, desktop connectors |
| Hand off a multi-step task ending in a real deliverable, spanning tools, or running on a schedule | **Handing work off** | **Cowork** — folder access, connectors, scheduled tasks, subagents |
| Write, test, run and ship code in a codebase | **Building software** | **Code tab** — Local or Cloud, visual diffs, terminal, git |

**Chat** is right when the answer changes what you ask next, when you want your judgement on every turn, or when it's small enough that setting up a task is overhead.

**Cowork** is right when the task has several sequential steps, ends in a real file (docx, xlsx, deck, PDF) saved into your folder rather than handed back as a download, spans several tools, or should run on a cadence. Handing off isn't stepping back: Claude asks scope questions, shows its plan, streams its progress, and — when set to ask before acting — stops for approval on things like sending mail or sharing a file.

Cowork specifics: **local folder access** (reads and saves back in place — the concrete difference from Chat); **scheduled tasks** (run remotely, so they fire even when the machine is asleep — unless the task needs local files, which requires the app open); **subagents** (parallel background workers with their own context, one deliverable back); **projects** (workspace with its own files, instructions, memory); **plugins** (role-shaped bundles of skills/connectors/agents, under Customize → Plugins). Pro, Max, Team, Enterprise.

**Code tab** autonomy settings: manually approve / accept edits / plan-first. Local (your folder, local tools, dev server) or Cloud (GitHub repo, sessions survive closing the app).

### Browser use vs web search
Web search reads *about* the web — a public index, text back, read-only. **Claude in Chrome** acts *on* the web, inside your real Chrome session, so it inherits your logins.

What the browser gets you that search can't:
- Pages behind a login — university library, AEMO/industry partner portals, internal tools.
- Pages with no API, or content rendered by JavaScript.
- **Actions**: clicking, typing, filling forms, multi-step flows across tabs.
- Debugging live apps — console logs, DOM state.

Available on all paid plans (Pro, Max, Team, Enterprise). Requires site-level permissions granted in the extension.

### Computer use
Claude operates the machine directly — clicking, typing, opening apps — for things with no connector and no web page. Research preview, **Pro and Max only** (not Team/Enterprise), in Cowork and Claude Code on the desktop app, macOS and Windows.

Permissions: per-app approval prompt before Claude touches each application; investment and crypto apps blocked by default; user-defined blocklist for anything else.

> [!important] Prefer the most direct path
> **Connector > browser > computer use.** A Gmail connector beats driving Gmail's UI; the browser beats screen-clicking a website. Screen interaction is the slowest and most brittle option — complex multi-step flows often need retries.

> [!warning] Limits and cautions
> Desktop must stay awake. No sandbox between Claude and your apps. Anthropic explicitly advises against using it for financial accounts, healthcare, legal documents or personal information management, and says to close sensitive files first. Groceries: fine. Paying an invoice from your bank: don't.

Sources: [Let Claude use your computer in Cowork](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork), [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) — checked 2026-08-29.

## 10. Plans

| | Team | Enterprise |
|---|---|---|
| Price | $20/seat/mo annual ($25 monthly) | $20/seat + usage at API rates, annual only |
| Users | 2–150 | Custom |
| Context window | 200K | 500K |
| SSO, central billing, admin connector controls | Yes | Yes |
| SCIM provisioning | — | Yes |
| Audit logs | — | Yes |
| Compliance API | — | Yes |
| Fine-grained role-based permissions | — | Yes |
| Custom data retention | — | Yes |
| IP allowlisting / network access control | — | Yes |
| HIPAA-ready option | — | Yes |

Individual plans: **Free** $0; **Pro** $17/mo annual ($20 monthly) — adds Claude Code, Cowork, Design, Science, Projects, Research; **Max** from $100/mo — 5x or 20x Pro usage, priority at peak, early access.

> [!tip] Rule of thumb
> Team buys shared billing and basic admin. Enterprise buys the controls IT and legal ask for. No model training on your content by default on either.

Sources: [claude.com/pricing](https://www.claude.com/pricing), [Team vs Enterprise](https://codingscape.com/blog/how-to-choose-claude-team-vs-claude-enterprise) — checked 2026-08-29.

## 11. Practical Workflows (Databricks / PowerBI / Research)

### Use-case gallery (Lesson 11)
Anthropic keeps step-by-step guides at academy.claude.com/all?kind=use-case. The ones closest to my work:

**Research**
- *Plan your literature review* — organise the approach to reviewing academic sources.
- *Verify statistics from raw data* — double-check calculations and statistical analyses. Pairs directly with the eval habit in §3: give it data whose answer I already know.

**Finance / CFA-adjacent**
- *Build financial models* — create and refine projections.
- *Draft investment memos* — structure and write analyses.
- *Understand and extend an inherited spreadsheet* — decode a complex workbook and add functionality. Useful for any industry partner model I didn't write.

**General**
- *Generate project status reports* — consistent stakeholder updates.
- *Analyze patterns in user feedback* — extract insight from free-text responses.
- *Package your brand guidelines in a skill* — the template for turning any house standard into a skill (see §6).

## 12. Open Questions

_(to be filled)_
