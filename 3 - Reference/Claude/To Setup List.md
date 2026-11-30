---
title: To Setup List
tags:
  - claude
  - setup
  - checklist
  - planning
type: action
created: 2026-08-29
updated: 2026-08-29
---

# To Setup List

> [!info] How to read this
> **Part 1 is the priority order — start there.** Parts 2–4 hold the detail behind each item, and the reference material (safety rules, standing habits). Nothing has been removed; it's sorted.

> [!important] The governing principle
> **Build each layer when repetition tells you to, not in advance.** Items marked *later* are deliberately not urgent. Don't front-load.

> [!important] SOURCE OF TRUTH: Obsidian first
> Every skill, custom-instruction block, CLAUDE.md, subagent prompt and diligence statement is **written into the vault first, then copied into the tool**. Home: `3 - References/Claude/Configs/`.
> **The copy in the tool is the deployment; the copy in Obsidian is the source.**

---

# PART 1 — PRIORITY ORDER

## 🔴 NOW — this week (~2.5 h total)

| # | Item | ⏱️ | Why now |
|---|---|---|---|
| 1 | **Enable Code execution & file creation** (Settings → Capabilities) | 2 min | **Unblocks every skill.** Nothing else works without it |
| 2 | **Turn on web search** | 1 min | Unblocks Research; the only fix for the knowledge cutoff |
| 3 | **Add the Performance line** to personal preferences — *"challenge my assumptions rather than agreeing"* | 2 min | Fixes sycophancy on **every future conversation**. Two courses recommended it independently |
| 4 | **Message supervisor: AI disclosure + industry partner data governance** | 10 min to send | Long lead time, real consequences. **Starting the clock costs nothing** |
| 5 | **Test the university M365 connector** — permitted or blocked? | 2 min | Unblocks (or kills) the Word/Outlook/Teams route. Decides how paper editing works |
| 6 | **Back up anything irreplaceable** somewhere Cowork can't reach | 15 min | Safety gate. **Before** anything agentic touches files |
| 7 | **Create the `Configs/` folder tree** in the vault | 5 min | The container everything else goes into |
| 8 | **Write Cowork global instructions** (draft in Configs first) | 15 min | Applies to every Cowork session and scheduled task, permanently |
| 9 | **Point Cowork at ONE scoped working folder** | 5 min | The folder *is* the permission boundary |
| 10 | **Pick my exemplars** — best literature note · approved chapter · 10–15 good Anki cards | 60 min | **THE BOTTLENECK.** Skills built without examples encode my *description* of a standard, not the standard. Only I can choose these |
| 11 | **Define the Anki CSV format** in Anki — fields, deck, tags, note type | 15 min | Blocks the `anki-cards` skill entirely |

## 🟠 NEXT — this month

| # | Item | ⏱️ | Why here |
|---|---|---|---|
| 12 | **Build `obsidian-note` skill** | 45 min | Highest frequency; **its exemplar already exists** (this folder's seven notes). Ends the re-teaching problem |
| 13 | **Run the folder-brief calibration exercise** | 15 min | An eval where I know the answer — the only way to learn where to trust output |
| 14 | **Build `anki-cards` skill** | 45 min | Weekly use across CFA, French, Arabic, technical. Cheap, low risk |
| 15 | **Build the delegation deck (PPT)** — what I delegate to AI and what I don't | 1 h | Forces the Delegation decision I keep making implicitly. **Shareable with supervisor and industry partner** — turns an anxious topic into a defended boundary |
| 16 | **Set up the weekly AI/tech digest** (scheduled task, cloud) | 20 min | Keeps these notes from going stale; runs without my laptop on |
| 17 | **Add `alphaXiv` connector** | 10 min | **Prerequisite** for the literature-survey skill |
| 18 | **Build `paper-edit` skill** | 1 h | Needs the approved-chapter exemplar (#10) and the M365 answer (#5) |
| 19 | **Run `/setup-cowork`** | 10 min | Short interview; may surface a research plugin I'd never search for |

## 🟡 LATER — when the need actually appears

| Item | ⏱️ | Trigger to start it |
|---|---|---|
| **`literature-survey` skill** | 1.5 h | After alphaXiv is connected **and** verification habits are established on easier skills. **Highest risk of the four** |
| **Databricks git repo** (Git folders / Repos) | 1 h | The week I start using Claude Code daily |
| **Install Claude Code + VS Code extension** | 20 min | Same trigger as above |
| **`<local path removed>`** + repo `/init` | 30 min | Once the repo exists |
| **`databricks-house-style` skill** | 45 min | After a few weeks of coding with Claude, so it encodes real friction |
| **`forecast-eval` skill** (multi-file, real code) | 2–3 h | Before the next evaluation-heavy chapter. **Most valuable eventually** |
| **`cfa-l3-answer` skill** | 45 min | When CFA study restarts in earnest |
| **`thesis-writing` skill** | 45 min | When chapter drafting begins |
| **Context7 / Firecrawl / Databricks Genie connectors** | 10 min each | When a specific task wants one |
| **Subagents** (code-reviewer, research-explorer, academic-writer) | 20–30 min each | After Claude Code is in daily use |
| **Cowork projects** (PyNNLF, PyNRPF, industry partner, CFA) | 15 min each | When a stream of work recurs enough to want memory |
| **Remaining scheduled tasks** (Monday research brief, deadlines, career scan, news) | 20 min each | Build each by running it manually once, then `/schedule` |
| **Claude in Chrome** | 10 min | When I hit a university page with no connector |
| **Claude for M365 add-ins** | 20 min | Only if #5 comes back permitted |
| **Bundle my skills into a plugin** | later | Once 3–4 skills exist and work |
| **Hooks** (ruff auto-format; block on prod industry partner tables) | 30 min each | Auto-format when diffs annoy me. **The prod block: the day work points at real data** |

## 🔵 ONGOING — not setup, practice
`/clear` between tasks · Plan Mode first · be specific · verify the specifics not the prose · state the goal not just the format · anything corrected twice goes into a config file · **re-check this folder quarterly** for stale facts.

---

# PART 2 — Detail behind each item

## Phase 0 — Do first ⏱️ ~30 min total

- [x] **Enable Skills prerequisites** — Settings → Capabilities → turn on **Code execution and file creation**. Skills can't run without the sandbox. Then review which skills are toggled on.
- [x] **Add a Performance line to my personal preferences** ⏱️ 2 min — *"Challenge my assumptions rather than agreeing; if my framing is wrong, say so before answering."* Recommended independently by two courses ([Intro to AI Fluency] §8, [AI Capabilities & Limitations] §3) as the fix for the sycophancy fingerprint. **Draft it in `Configs/custom-instructions.md` first.**
- [x] **Check personal preferences** — Settings → General → *"What personal preferences should Claude consider?"* Already largely written; verify it still matches how I work.
- [x] **Turn on web search** — required for **Research** mode to function at all.
- [x] **Cowork global instructions** — **draft in `Configs/global-instructions.md` first**, then paste into Settings → Cowork → Global instructions → Edit. Starter:
  > I'm an Industry PhD student at university working on machine learning for load forecasting, collaborating with the industry partner Demand Forecasting team. I use Databricks (PySpark/SQL) and PowerBI daily. Shorthand: PyNNLF and PyNRPF are my forecasting packages; GRS is university Graduate Research School. Most deliverables are notebooks, .md notes, papers and slide decks. Answer concisely in paragraphs, not bullets — lead with the recommendation, background to one paragraph. Before writing code: explain the plan and ask up to 5 clarifying questions. Never assume — state assumptions and ask me to confirm. Let me review .md previews before creating final document files.
- [x] **Point Cowork at one real working folder** — scoped to one project, **not** all of Documents/Downloads/Desktop. Use real material, not toy files.
- [x] **Back up anything irreplaceable** ⏱️ ~15 min — before pointing Cowork anywhere, make sure a copy of anything I'd be sorry to lose lives somewhere **Cowork can't reach**. Claude asks before deleting, but the cost of a mis-clicked confirmation is the file.
- [x] **Run `/setup-cowork`** ⏱️ ~10 min — a short interview about the work I do, then it suggests and installs a matching plugin. Worth doing early: it may surface a research or analysis plugin I'd never have gone looking for.
- [x] **Run the folder-brief exercise** — *"Take a look at everything in this folder and write me a brief on what you've learned…"*, then check it against what I already know. This is the eval habit, and it's how I calibrate trust.

---

## Phase 1 — This week ⏱️ ~2–3 hours total

### Connectors
- [x] **Google Drive** ✅ *already connected* — read-and-search only; cannot edit files in place.
- [x] **Google Calendar** ✅ *already connected*.
- [x] **Microsoft 365** (university Outlook + Teams) — nope, doesn't work.
- [x] **Context7** — up-to-date library docs. Stops Claude writing PySpark against the wrong version.
- [x] **alphaXiv** — full-text arXiv search. Direct fit for literature review.
- [x] **Databricks Genie** — ask questions against workspace data. *Check industry partner/university data policy first.*
- [x] **Firecrawl** — papers, repos, live web research. Optional; overlaps with alphaXiv.

> [!warning] Adopt connectors sparingly
> MCP servers load **all** their tool definitions into context whether used or not. Run `/mcp` periodically and disable what isn't in play. Past 10% of the window, tool-search mode kicks in and gets less reliable.

### Claude Code
- [x] **Install Claude Code** and the **VS Code extension** — decided default surface (see Claude Code 101 §0).
- [x] **Set up a local git repo** synced through **Databricks Git folders / Repos** ⏱️ **~1 hour** (first time — auth, clone, verify sync both ways). Claude Code cannot touch workspace notebooks — code must live on disk.
- [x] **Run `/init`** in that repo to generate a first `CLAUDE.md`, then trim it.
- [x] **Write `<local path removed>`** (personal, all projects) — my coding preferences: plan and 5 questions first, minimal code, comments for debuggability, Databricks-friendly by default.
- [x] **Practise the discipline**: `/clear` between tasks · one task per session · commit before turning it loose · plan written to `docs/plan-<thing>.md`, not left in the conversation.

---

## Phase 2 — Skills to build ⏱️ ~30–45 min each, except `forecast-eval` - backlog someday, maybe prioritise the thesis related thing.

_In priority order. Build one at a time, use it for a week, then build the next._

**Save each finished `SKILL.md` (and its references/scripts) into `Configs/` in the vault as well as installing it.** Build by conversation, not by hand-writing files. Opening line that works:
> *"I want to build a skill for [the recurring process]. Walk me through what you need to know."*

Claude interviews you (what it does · when it triggers · what good output looks like · what resources inform it) and outputs a ready-to-install folder. To revise later, just state the correction — Claude updates the skill in place. Installed skills live under **Customize**.
 Personal skills → `<local path removed><name>/SKILL.md` (Windows: `C:/Users/<me>/.claude/skills/`). Use **forward slashes everywhere**.

- [ ] **1. `obsidian-note`** *(single file)* — vault conventions: frontmatter fields, heading structure, callouts for key rules, **no wikilinks**, merge into the right section rather than appending.
  Description draft: *"Formats study notes for my Obsidian vault. Use when taking notes, summarising a course or reading, or adding to an existing vault note."*
- [ ] **2. `cfa-l3-answer`** *(single file)* — Kaplan Schweser and CFAI material only; exam format (direct answer + brief justification); command-word discipline (justify vs discuss vs calculate); constructed-response structure.
- [ ] **3. `databricks-house-style`** *(single file)* — plan and five clarifying questions before code; minimal rows; commented; PySpark/SQL idioms; cluster and table naming conventions. Include examples of code I was happy with.
- [ ] **4. `forecast-eval`** *(MULTI-FILE)* ⏱️ **~2–3 hours** — the script is real code that must be written and tested. The one that most protects consistency across thesis chapters.
  - `SKILL.md` — the backtest protocol: horizons, train/test splits, baselines.
  - `scripts/backtest_metrics.py` — MAPE and pinball loss computed by **tested code**, so numbers are identical every run. *Instruct Claude to **run** it, not read it.*
  - `references/plot-conventions.md` — loaded only when making figures.
- [ ] **5. `thesis-writing`** *(single file)* — citation style, Zotero handling, chapter structure, supervisor-acceptable voice.

> [!important] Don't forget the `references/` folder — the underrated block
> A skill isn't only instructions. **References teach Claude my standard** far more reliably than prose describing it. Attach:
> - `thesis-writing` → a chapter my supervisor approved.
> - `forecast-eval` → a past evaluation table I was happy with.
> - `obsidian-note` → an existing note in the house format.
> - `databricks-house-style` → a notebook whose code I'd be happy to submit.
> Collect these files *before* building each skill — it's the slow part.

> [!important] Eval each skill before relying on it ⏱️ +~15 min per skill
> `skill-creator` runs this as part of building: it generates realistic prompts and shows **with-skill vs without-skill** outputs side by side.
> - The **without** output is the baseline — the question is *"is this better than Claude unaided?"*, not *"is this okay?"*
> - **Write the house rules as a checklist first** (e.g. for `forecast-eval`: states the horizon · reports MAPE *and* pinball · names the baseline · flags any split change). A checklist turns taste into a score.
> - Feedback must be **specific** — "it skipped the baseline comparison", not "not quite right".
> - **Change one thing per round**, re-run, see what moved.
> - Shipping bar: **the cases I care about beat the baseline, and I've named the cases it doesn't handle yet.** Not perfection.

> [!tip] Skill-writing rules to remember
> - The **description is the trigger** — write *"Use when…"*, and **enumerate several real phrasings** of how I'd actually ask.
> - Keep `SKILL.md` **under 500 lines**; split to `references/` beyond that.
> - Use **specific names** (`forecast-eval`, not `eval`) to avoid priority collisions.
> - **Restart Claude Code** after any skill change.
> - Test with 3–4 phrasing variations; if one fails to fire, add those keywords.
> - Run the **skills validator** before relying on one.

---

## Phase 2b — Plugins ⏱️ ~10 min to install, ~30–60 min to customise - backlog someday

- [ ] **Check the Directory first** — Customize → Plugins. Anthropic publishes role plugins (finance, legal, sales, marketing, support, PM). None fits "PhD load-forecasting researcher" exactly, but a research- or analysis-shaped one may be close enough to adapt.
- [ ] **If I install one, customise it** — Customize → Plugins → [name] → **Customize** opens a Cowork task. Point it at my real examples: *"Here are three evaluation reports I was happy with. Update the [skill] so the format and tone match these."* A marketplace plugin is a **strong default, not a final answer**.
- [ ] **Eventually: bundle my own** ⏱️ later, not now — once `forecast-eval`, `thesis-writing` and `databricks-house-style` exist and work, bundling them **is** a plugin. Genuinely useful to hand to a future student or the industry partner team. *Start small, one skill at a time; the plugin emerges at three or four.*

---

## Phase 3 — Subagents ⏱️ ~20 min each - backlog someday.

- [ ] **`code-reviewer`** ⏱️ ~30 min (the output format takes the thinking) — tools: `Read, Grep, Glob, Bash` (Bash only so it can run `git diff`). **No `Edit`/`Write`.** System prompt must define the **output format**: Summary · Critical · Major · Minor · Recommendations · Approval Status · **Obstacles Encountered**.
- [ ] **`research-explorer`** — tools: `Glob, Grep, Read` only (genuinely read-only; Bash is *not* read-only). Require `file:line` citations for every claim.
- [ ] **`academic-writer`** — the case for a custom system prompt: Claude Code's default voice is concise and code-focused, which is wrong for thesis prose. Different tone, audience and structure instructions.

> [!warning] Don't build these
> **"Expert" personas** (adds nothing — Claude already has the knowledge) · **sequential pipelines** (reproduce → debug → fix loses information at every handoff) · **test runners** (hide the output needed to diagnose; measured worst of all patterns).

---

## Phase 4 — Hooks ⏱️ ~30 min each — only when they annoy me

- [ ] **`PostToolUse` auto-format** — matcher `"Edit|MultiEdit|Write"`, runs `ruff format` on Python edits. Cheap, set once, removes noise from every diff.
- [ ] **`PreToolUse` block on production industry partner tables** — **set this up the day the work points at real data rather than a dev copy.** Exit code 2 blocks and feeds the reason back to Claude. This is the one where "Claude usually gets it right" isn't good enough.

Everything else waits. Hooks are a team-and-production tool; solo, I'm the enforcement.

---

## Phase 5 — Cowork projects & scheduled tasks ⏱️ ~15 min per project, ~20 min per scheduled task

- [x] **Projects** — one per stream. Candidates: **PyNNLF**, **PyNRPF**, **industry partner collaboration**, **CFA L3 study**, **thesis chapters**.
  Each gets: instructions (scoped) · context folder(s) · scheduled tasks. **Memory builds itself inside a project** — which is the reason to work inside one rather than in loose sessions.
- [x] **Scheduled tasks** — see the parked backlog in [Introduction to Claude Cowork] §3. Build each by **running it manually once, checking the output, then `/schedule`**.
  Decide **desktop vs cloud** per task: anything needing local files → desktop; news scans and job-posting scans → cloud, so they run without the laptop on.

---

## Open decisions / blocked ⏱️ mostly minutes, one unknown

- [x] **university M365 connector** — permitted or blocked? Two-minute test; also a policy question about connecting a university mailbox to a personal Claude account.
- [x] **Obsidian vault access** — *decided 2026-08-29:* keep Google Drive on **streaming**, accept stage-and-commit round-tripping rather than mirroring the whole Drive locally. Revisit only if editing becomes painful.
- [x] **Claude for M365 add-ins** (Excel / PowerPoint / Word) — install from Microsoft AppSource if university allows. Best path for editing an **already-open** file; Cowork remains the right path for creating files and batch work.
- [x] **Disclosure & data governance — ASK, don't assume** ⏱️ ~30 min of asking, unknown to resolve. What do **university** and my target **journals** require me to state about AI-assisted work? What does the **industry partner agreement** permit regarding data leaving an approved boundary? A real Diligence gap with consequences ([Intro to AI Fluency] §3). Best raised with my supervisor rather than researched alone.
- [x] **Claude in Chrome** — install the extension for pages behind a university login with no connector. Public beta: low-risk tasks on trusted sites only.


### My delegation map — a deck ⏱️ ~1 hour
- [ ] **Build a PPT summarising what I delegate to AI and what I don't.** Not a setup step exactly — a thinking artefact. Writing it forces the Delegation decision I've been making implicitly (see [Intro to AI Fluency] §6).

**Suggested structure:**
1. **The three modes** — automation · augmentation · agency. Where my current use actually sits (mostly automation).
2. **Mine alone** — framing the research question · deciding what's defensible · interpreting what a result means for the grid · the argument of a chapter · anything I'll be examined on.
3. **Shared / augmentation** — choosing between modelling approaches · diagnosing why a model underperforms · structuring a chapter · stress-testing an interpretation.
4. **Delegated** — data cleaning and transformation · running a defined evaluation protocol · literature sweeps · drafting prose from decided content · formatting and figures · recurring briefs.
5. **The boundary and why it sits there** — Discernment is bounded by expertise ([Intro to AI Fluency] §10): in my domain my judgment is the check; adjacent (CFA, stats beyond my training) it's partial, so demand sources; outside (law, policy) it's near zero, so verify externally.
6. **Verification per category** — what check applies to each delegated task, so the map is operational rather than decorative.
7. **Disclosure and accountability** — what I state about AI assistance, and the fact that I own every number regardless of what produced it.

> [!tip] Two uses beyond my own clarity
> A version of this is worth showing my **supervisor** (it makes the AI question concrete rather than anxious) and the **industry partner team** (it demonstrates a considered boundary rather than an assumed one). Also a natural companion to the disclosure question below.


### Staying current — AI / tech news & tips ⏱️ ~20 min to set up - backlog.
- [ ] **Weekly AI & technology digest** (scheduled task, cloud — no local files needed, so it runs without the laptop on). Scope it deliberately, or it becomes noise:
  - **Anthropic product changes** — new models, Claude Code / Cowork / Skills features, deprecations. *This is the one that keeps these notes from going stale.*
  - **Practical technique** — prompting, agent patterns, context management. Things that change how I work, not press releases.
  - **ML for forecasting** — new methods, benchmark results, notable papers (overlaps the Monday arXiv brief; keep them separate or merge).
  - **Energy-sector AI** — what utilities and grid operators are actually deploying.
- [ ] **Ask for a "what changed for me" framing**, not a headline list — e.g. *"anything here that changes how I should be using Claude, or that affects load forecasting practice? Say so explicitly, and skip the rest."*
- [ ] **Re-check this folder quarterly** against what's changed. These notes have dated facts in them (plan features, connector capabilities, model pricing) — set a reminder to verify rather than trusting them indefinitely.

---

## Safety rules (adopt from day one)

- **One folder per task.** Never the whole vault, never the whole university drive. The folder *is* the boundary.
- **First run of any scheduled task goes against a copy**, and drafts rather than sends. Point it at live data only once I've seen it behave.
- **Spell out destructive verbs.** "Remove the section from the draft, but keep the file" — not "cut the section".
- **Name the bounds in the prompt** ("only the 3 most recent files", "draft only, don't send") — it narrows the work *and* makes drift visible.
- **Read the plan** in the progress tab before letting it run.
- **Stop on "something feels off"** — files or sites I didn't mention, or scope creeping. That instinct is a real signal.
- **Read confirmation dialogs.** Most mistakes are mis-clicked confirmations, not failed safeguards.
- **Not for Cowork:** industry partner/participant data outside an approved boundary · anything I wouldn't let a quick, smart colleague do unsupervised · anything needing an audit trail (**Cowork activity isn't in audit logs or data exports**) — keep outputs and scripts in git, which does have a trail.

---

## Standing habits (not setup — practice)

- **`/clear` between tasks**, `/compact` only mid-task, `/context` to diagnose.
- **Plan Mode first** on anything unfamiliar; write the plan to a file.
- **Be specific** — vague prompts cost *more* context, not less.
- **Test against known answers** before trusting output on unknown ones.
- **Never paste** credentials, API keys, or participant/customer data.
- **Anything corrected twice** → CLAUDE.md (if always true) or a skill (if task-specific).
