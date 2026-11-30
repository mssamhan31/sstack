---
title: Claude skill build plan - PhD research and writing skills
date created: 2026-08-30
tags: [claude, skills, phd, workflow]
type: plan
status: draft for review
---

# Claude skill build plan

Plan only. Nothing has been built yet. Correct this file and I will execute against it.

## 1. Scope

Four skills, replacing the five bullets under "Next action" in the sprint note *Build my AI skill library*:

| # | Skill name | Job | Primary output |
|---|---|---|---|
| 1 | `phd-lit-search` | Literature review **and** reference/citation finding, merged | .md synthesis + evidence table, `.ris` and `.bib` |
| 2 | `phd-prewriting` | Everything before you write prose: outline, argument skeleton, evidence mapping | .md outline + evidence table |
| 3 | `phd-paper-editing` | Redline a draft | `.docx` with tracked changes + Word comments, authored as Claude |
| 4 | `phd-paper-review` | Score a draft against the supervisor checklist | PDF report per checklist section 5 |

Decisions taken in the planning conversation, recorded so they are not relitigated: literature review and citation finding merge into one skill because they share one search-and-verify engine and differ only in output shape; editing and review stay separate because redlining and scoring are different jobs; IEEE numeric style, both `.ris` and `.bib` exported every time; every literature output carries the original relevant quotation and an openable link; search depth is asked each time rather than defaulted; paywalled sources are included but flagged abstract-only; skill sources live in `3 - References/Claude/Skills`.

## 2. What exploration found

**The supervisor checklist is two documents in one.** Sections 1 to 4 are a defect checklist - 9 repeated mistakes, then hard, semi-objective and subjective items. Section 5 is a separate specification for a scored PDF report with a 0 to 10 scale, a 7.0 acceptance threshold, two review modes (development draft vs final submission), and a mandated report structure. Sections 1 to 4 drive skill 3. Section 5 drives skill 4. The file is copied verbatim into both skills as a reference file so neither depends on a OneDrive path being connected at run time.

**Word tracked changes are genuinely available.** A `.docx` is a zip of XML. Edits wrapped in `<w:ins>` and `<w:del>` elements carrying `w:author` and `w:date` render in Word as real tracked changes attributable to a named author, and Word comments can be injected the same way. There is a validator that flags any text altered *without* a revision mark, which is the dangerous failure - a silent edit that looks like your own writing. Skill 3 runs that validator as a mandatory gate.

**Network constraints shape the search engine.** Direct API calls are blocked from both the cloud shell and the shell on your machine. Fetching the same endpoints as URLs works for Crossref and Unpaywall; OpenAlex and Semantic Scholar return 429 on the shared address; the arXiv API is disallowed by robots. Discovery therefore runs through web search, and Crossref is the gate every candidate must pass before it may be cited.

**The university library proxy works and was tested.** Opening `<university-library-proxy>?url=<target>` in the browser pane resolved your Shibboleth and Microsoft single sign-on session without any credential entry and returned full text for an Applied Energy article that Unpaywall reports as closed - abstract, nomenclature and body. This is the single biggest lift available to the design: it moves most Elsevier and IEEE papers from abstract-only to full text, which is what makes verbatim quotation possible across your actual field.

**The vault does not mount in the shell.** `<local path removed>` is a Drive stream path; it is readable and writable through the file-transfer tools but not through a shell. Slower, not blocking.

## 3. Shared foundation: the zero-hallucination protocol

One reference file, `zero-hallucination-protocol.md`, copied into skills 1, 2 and 3. It is the load-bearing piece; the skills themselves are thin wrappers around it.

**The gate.** A citation may only appear in output if, during this run, the tool resolved it against Crossref and got back a matching record. DOIs are never constructed, inferred, or recalled from memory. If Crossref has no record, the source is either dropped or listed in a separate "unverified, do not cite" section - never silently promoted.

**The quote rule.** An exact quotation may only appear if the text was actually retrieved this run - open-access PDF via Unpaywall, publisher HTML, or the Crossref abstract. Before output, each quotation is checked by literal substring match against the retrieved text by script, not by eye. A quotation that fails the match is deleted, not repaired.

**The retrieval ladder**, tried in order until full text is obtained: open-access copy located by Unpaywall; publisher HTML fetched directly; the university library proxy in the browser pane; the Crossref abstract. Only the first three yield `FULL TEXT`.

**Full-text status is always declared.** Every source carries one of: `FULL TEXT`, `ABSTRACT ONLY`, or `METADATA ONLY`. Abstract-only sources may support claims traceable to the abstract and may not be quoted beyond it.

**Source tiers**, per your stated priority, labelled on every row: T1 peer-reviewed journal article, T2 conference paper, T3 preprint (arXiv, SSRN, TechRxiv), T4 industry or government report (AEMO, AER, CSIRO, IEA, industry partner), T5 other. Within a tier, prefer recent and prefer higher citation counts, but never at the cost of relevance.

**A provenance ledger** is kept during the run - source key, Crossref record, retrieval method, full-text status, quote verified yes/no - and a verification pass runs over it before anything is written out.

**"Nothing found" is a valid answer** and is preferred to a weak or padded citation. The skill says so plainly rather than filling the table.

## 4. Skill 1: `phd-lit-search`

Triggers on: literature review, find papers on, what does the literature say, find me a citation for, find a reference supporting.

**Step 0, mandatory clarifying questions**, asked once, in a single round: the research question in one sentence; scope boundaries and what is deliberately out; quick scan (8 to 12 sources) or systematic (30 to 50, with a screening log and stated inclusion criteria); date window; venue or domain constraints; known works that must be included.

**Filing follows your standing vault rule, not a question.** Literature notes are reading notes, so they go to `3 - References`. The skill searches there for an existing note on the topic and extends it; it creates a new note only when nothing fits, and falls back to `0 - Inbox` when the topic does not clearly belong anywhere.

**Search.** Build a keyword set with synonyms and spelling variants (net load / netload / net-load; behind-the-meter / BTM). Discovery by web search across Crossref, arXiv, IEEE Xplore, ScienceDirect and the grey-literature sites. Every hit resolved through Crossref. Deduplicate by DOI. Screen on title and abstract against the stated criteria. Retrieve full text where Unpaywall reports an open location.

**Output.** A vault note with a short synthesis in prose - findings organised by theme, not one paragraph per paper - followed by the evidence table, which is the same table skill 2 consumes:

`Summary statement | Exact quote | Source (Author, Year, Title) | Tier | Full-text status | Link`

Plus `refs.ris` and `refs.bib`, both generated from the verified Crossref records rather than typed, so what you import into Zotero cannot drift from what the table says. Systematic mode adds a screening log: query strings run, hits returned, excluded with reason.

**The proxy step, now confirmed.** Paywalled sources that survive screening are retrieved through the university proxy in the browser pane. Three constraints shape how it is used. It is slow, roughly one page load per source, so it runs only on the shortlist after screening, never during discovery. It depends on your single sign-on session being live; if it is not, the skill says so and falls back to abstract-only rather than stalling. And each new publisher domain may need a one-time browser approval from you, which is a click, not a blocker. No credential is ever entered - the skill rides your existing session or reports that it cannot.

## 5. Skill 2: `phd-prewriting`

Triggers on: outline this paper, structure this argument, plan this chapter, help me before I write.

Hard constraint stated at the top of the skill: **it does not draft prose.** Its outputs are outlines, argument maps, evidence tables and question lists. Any paragraph it produces would be in its voice, not yours, and you keep final responsibility for every word.

**Step 0 questions:** target venue and its length and format limits; paper type (method, application, review, software); the contribution in one sentence; what already exists in draft; deadline.

**Outputs:** a section-by-section outline where each section carries its one-sentence message; an argument skeleton mapping each claim to the evidence and the verified source that supports it, with gaps left visibly empty rather than filled; a figure and table plan; a pressure-test of the novelty claim - what a hostile reviewer would say and what evidence would answer them; and a list of claims currently unsupported, which becomes the input to another run of skill 1.

## 6. Skill 3: `phd-paper-editing`

Triggers on: edit this paper, redline this, track changes on this draft, proofread this chapter.

**File handling, and it is deliberately constrained.** The thesis draft folder is never connected, so no skill can write to it - `device_commit_files` refuses any path outside a connected folder, which makes this a wall rather than a promise. Drafts arrive as chat attachments. All outputs go to `05_Thesis/AI Artifacts/`, the one connected writable folder. Before anything else, the skill copies the incoming file unchanged to `05_Thesis/AI Artifacts/archive/<name>_<YYYYMMDD-HHMM>.docx`. The original is never edited in place; the redline is always a new file.

Output is a redlined `.docx` where every change is a real Word tracked change authored as **"Claude (AI reviewer)"** with the run date, plus Word comments for anything requiring your judgement, plus a short `.md` change log grouping edits by checklist category.

**The edit-versus-comment rule**, which keeps the skill inside your standing instruction not to have your prose rewritten: a mechanical defect with exactly one correct fix - a misspelling, a missing article, a wrong cross-reference number, an inconsistent unit, an undefined acronym on first use - becomes a tracked edit. Anything requiring an authorial decision - a claim that looks over-scoped, an unclear novelty statement, a paragraph that would read better reordered - becomes a **comment** describing the problem and the pattern, not an edit. The skill never rewrites a passage wholesale.

**Checks run**, drawn from checklist sections 2.1 to 2.9 and 3.1: an abbreviation table built by scanning for first use against every later use; a terminology consistency table for model, dataset and forecast-type names; a numerical cross-check reconciling every figure quoted in the abstract, tables, results and conclusion; citation-to-reference matching; cross-reference integrity for every Section, Figure, Table and Equation mention; Australian spelling; and the sentence-level grammar and clarity pass, with extra weight on the abstract, introduction, novelty statement and conclusion as you asked.

**Mandatory gate before delivery:** the validator runs with `--original` and `--author` to confirm no text was changed outside a revision mark. If it flags anything, the file is not delivered until it is clean.

## 7. Skill 4: `phd-paper-review`

Triggers on: review this paper, score this draft, is this ready to submit, run the checklist.

Implements checklist section 5 as written, with no reinterpretation: asks the review mode and defaults to development draft; scores the 9 repeated mistakes and every subsection of 2, 3 and 4 out of 10; applies the calibration rule that a category with no visible defect scores 9.5 to 10.0; separates findings into hard, semi-objective and subjective; quotes the exact problematic text for every hard issue and names the checklist item it violates; gives one overall score against the 7.0 threshold with the verdict wording specified; and closes with the release-decision page and the five highest-priority fixes. Output is a PDF written to `05_Thesis/AI Artifacts/`, with the same archive-first rule as skill 3.

## 8. File layout

Skill sources, in the vault:

```
3 - References/Claude/Skills/
  00 - Skill build plan.md                     <- this file
  zero-hallucination-protocol.md               <- shared, copied into skills 1-3
  supervisor-master-checklist-v4.md            <- copy of the OneDrive file
  phd-lit-search/SKILL.md
  phd-prewriting/SKILL.md
  phd-paper-editing/SKILL.md
  phd-paper-review/SKILL.md
```

Working files, on OneDrive:

```
05_Thesis/
  02_Draft/                <- never connected, never written to
  AI Artifacts/            <- connected, the only writable location
    archive/               <- timestamped copies of every input, taken before any edit
```

## 9. Installation - read this, it is a real constraint

**Skills stored in the vault do not run.** Claude only loads skills from its own skills location. The vault copies are your readable source of truth and version history; the working skills are installed separately from them.

**The route: zip upload.** Each skill is a folder containing `SKILL.md` plus its reference files, zipped with the folder as the zip root, then uploaded once under **Customize > Skills** on claude.ai. Four zips, one sitting. This is the right route rather than the in-chat save card, because the save card carries a single `SKILL.md` and cannot bring the reference files with it - and the reference files are where the protocol and your supervisor checklist live. Uploading once installs them account-wide, so they are available in Cowork, chat and mobile without repeating this.

I will produce the four zips alongside the vault copies. Your part is the upload.

### Keeping the two copies in sync

Two copies exist and neither one tells you when the other has moved. Both failure directions have already happened, so treat this as the operating rule rather than a caution.

**The vault is the source. claude.ai is the runtime.** Neither reads the other.

- **Edit the vault, and nothing changes.** The live skill keeps running the old text until the folder is re-zipped and re-uploaded. A checklist edit that is never uploaded looks done in Obsidian and has no effect on any review.
- **Edit on claude.ai, and the vault goes stale.** The next upload from the vault silently reverts that change. On 1 September the `phd-paper-editing` author string was changed to `Samhan's AI - Claude` on claude.ai only; the vault source still said `Claude (AI reviewer)` three days later, and a routine re-zip would have reverted it without warning.
- **The in-chat save card writes to claude.ai only, and only `SKILL.md`.** It cannot carry reference files at all. So a save-card edit both bypasses the vault and cannot touch the checklist.

**The rule: change the vault, then re-upload. Never edit on claude.ai.** If a change was made on claude.ai, bring it back to the vault before making any other edit, or it is lost at the next upload.

**A reference file shared between skills is two files.** `supervisor-checklist-v4.md` lives under both `phd-paper-editing/references/` and `phd-paper-review/references/`. Editing one leaves the two skills scoring the same draft against different rubrics, and nothing warns you. Every checklist edit goes into both copies, and both zips get rebuilt.

**Checks before uploading:**

1. `SKILL.md` frontmatter still parses, and `description` still says *when to use the skill* - not what changed in it. The description is what decides whether the skill fires; a changelog line there breaks triggering.
2. Shared reference files are byte-identical across the skills that carry them.
3. Any heading you inserted has not duplicated a number further down the file.
4. The zip has the skill folder as its root, with `references/` inside it.

**How to tell what is actually live.** Ask Claude in a session to read the installed skill and report a distinctive line from it. The installed copy is what runs; the vault copy is only what you meant to run.


## 10. Build order

Protocol and checklist reference files first, since three skills depend on them. Then skill 3, because it is the one with a mechanical failure mode worth testing early - build it, run it on a real draft, confirm the tracked changes open correctly in Word under the right author name, and only then continue. Then skill 4, which shares the checklist. Then skill 1, then skill 2, which consumes skill 1's output format and should be written after it is settled.

## 11. What is needed from you

Nothing is outstanding on the design. Two mechanical steps before the build can be tested:

1. Create `05_Thesis/AI Artifacts/` and connect it in the desktop app.
2. Attach a chapter `.docx` to the conversation when you want the redliner tested - Chapter 7 PyNRPF is the obvious first case.

Resolved during planning: literature review and citation finding merged; editing and review split; university proxy in; filing to `3 - References` by your standing rule; installation by zip upload; draft folder never connected; archive-before-edit.
