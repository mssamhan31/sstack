---
title: AI Delegation Map
tags:
  - claude
  - config
  - decision
  - ai-fluency
type: decision
status: active
created: 2026-08-30
updated: 2026-08-30
---

# AI Delegation Map

> [!note] Scope
> Covers the three places I actually use AI at volume: thesis and paper writing, coding (PhD and industry partner), and slide decks. Everything else is out of scope until it becomes a real pattern rather than a one-off.
> Builds on the first-pass map in "Intro to AI Fluency" §6 and the diligence position in §12 of the same note.

---

## 0. Summary

**AI is my brainstorming partner, exploration partner, editor and reviewer. Never my author, my methodologist, or my judgement.** Exception: in code, AI writes the lines — I own the specification, the method and the validation.

| Domain | To AI | Mine |
|---|---|---|
| **Writing** | Ideation, literature search and triage, sentence-level editing, formatting and cross-references, review against my acceptance checklist | **Every original sentence.** The argument, and what to act on |
| **Coding** | Brainstorming, planning, writing the code, documentation, review | Methodology, judgement, validation, every number that ships |
| **Slides** | Structure, build, figures, polish | The message, and every claim on every slide |

**Four red lines:** original prose · confidential industry partner and participant data · methodology, judgement and interpretation · the final front-to-back human read.

**Verification scales with consequence:** citations opened, numbers reproduced, code run against a known-good result, method suggestions traced to a primary source, edits understood before accepted.

**Disclosure:** specifically, and before being asked. Venue policy is checked at each submission; where it is silent, I disclose to my own standard anyway.

---

## 1. Thesis and paper writing

| Activity | AI does | Stays mine | How I verify |
|---|---|---|---|
| **Brainstorming and ideation** | Generates angles, counter-arguments, framings I had not considered; plays devil's advocate on my framing | Choosing which idea is worth pursuing; whether it is defensible; whether it is novel | Judgement call, no verification step needed — nothing ships from this stage |
| **Exploration and literature review** | Search, triage, synthesis; mapping who says what and where the gap is | Deciding what the gap actually is and whether my contribution fills it | Every citation opened and checked against the original before it enters a draft. Quotation must match the source verbatim |
| **Drafting** | Nothing | **All original prose, front to back.** The argument, the sentences, the voice | n/a — this is a red line, not a checkpoint |
| **Editing** | Spelling, grammar, clarity, consistency at sentence level, with the pattern explained so I learn it. Cross-references, author names and affiliations, disclosure statements, reference formatting, house style | Accepting or rejecting every change. Anything that alters meaning rather than expression | Read every diff. A correction I do not understand does not go in |
| **Review** | Runs the draft against my acceptance checklist — built from past supervisor and reviewer feedback — and reports what fails | Deciding what to act on. Whether a criticism is right | Full front-to-back human read after every AI review round, never instead of one |

**Why the split sits here.** The examinable object is the argument, and the argument only exists once it is in sentences. If AI writes the sentences I cannot honestly claim the argument is mine, and I lose the thing the PhD is actually for. Editing and review are different: they operate on an argument I have already committed to, so they sharpen rather than substitute.

---

## 2. Coding — PhD and industry partner

| Activity | AI does | Stays mine | How I verify |
|---|---|---|---|
| **Brainstorming** | Options for approach, libraries, data structures; failure modes I have not thought of | Which option, and why | Nothing ships from this stage |
| **Planning** | Writes the implementation plan to a `.md` file — files touched, flow, risks | Correcting the plan before any code is written. The methodology it encodes | I read and edit the plan file. No plan, no code |
| **Writing code** | **Writes it.** Functions, pipelines, tests, refactors, PySpark and SQL | The specification it is written against | Runs on real data; output reconciled against a known-good result or hand calculation |
| **Documentation** | Docstrings, README, inline comments, method write-ups from the code | Confirming the documented behaviour is the intended behaviour | Read against the code, not against the AI's description of the code |
| **Review** | Reads my code and flags bugs, edge cases, inefficiency | Deciding what is a real defect | Reproduce the flagged failure before fixing it. An unreproduced bug report is a hypothesis |

**Why the split sits here.** Code is verifiable in a way prose is not — it either reproduces the known result or it does not — so authorship of the lines matters far less than authorship of the specification. What is not verifiable by running it is the methodology: why this feature set, why this validation split, why this error metric. That stays entirely mine, and every number that reaches a thesis, a paper or an industry partner deliverable is mine regardless of what produced it.

---

## 3. Slide decks

| Activity | AI does | Stays mine | How I verify |
|---|---|---|---|
| **Structure** | Proposes a narrative arc and slide-by-slide outline for the audience I name | The message, and what the audience needs to leave with | Sense-check against the audience, not against the outline's internal logic |
| **Build** | Drafts slide content from decided material, builds figures, handles layout and formatting | Every number and claim on every slide | Each figure traced back to the source data; each claim traced back to a result I produced |
| **Polish** | Consistency of style, wording, spelling; tightening text to fit | Final read before presenting | Front-to-back pass, same as writing |

Slides are lower stakes than a paper, and the drafting red line relaxes: a slide is a prompt for what I will say, not a claim standing on its own. The claims on it are still mine.

---

## 4. Red lines

Four things never go to AI, in any tool, under any deadline pressure.

1. **Original drafting of my prose.** Thesis and paper text is written by me. AI edits sentences I wrote; it does not write sentences for me to approve.
2. **Confidential industry partner and participant data.** No customer, network or participant data crosses an approved boundary — not into a chat window, not through a connector, not into a Cowork session. Where data is needed, it is synthetic, aggregated or already public.
3. **Methodology, judgement and interpretation.** Which method, what is defensible, what a result means for the grid. AI may argue with me about these; it does not decide them, however good the suggestion is.
4. **The final front-to-back check.** Every deliverable gets a complete human read before it leaves my hands. An AI review round is an input to that read, never a replacement for it.

---

## 5. Verification protocol

Verification effort scales with what happens if the output is wrong.

| Output type | Check |
|---|---|
| Citation or quotation | Open the source. Confirm the quotation verbatim and that it supports the claim I am making with it |
| Number, table, figure | Reproduce it from the source data, or reconcile against an independently computed value |
| Code | Run it on real data and compare against a known-good result. Tests that only the AI wrote are not evidence |
| Method or approach suggestion | Find the primary source for it before adopting it. Plausible reasoning is not a reference |
| Prose edit | Understand why the change is right. If I cannot explain the rule, the edit does not go in |
| Anything examinable | The above, plus a front-to-back read with the AI closed |

**Trail.** Scripts and outputs live in git. Cowork activity is not captured in audit logs or data exports, so anything that might need to be shown to an ethics or data-governance review has to leave a trace elsewhere by design.

---

## 6. Disclosure position

**Default:** disclose specifically, before being asked. A precise statement of what was delegated and what was verified reads as rigour; silence reads as evasion once discovered.

| Audience | What I state |
|---|---|
| **Supervisor** | Open account of how I am working, including tooling. No standing disclosure needed, but nothing hidden |
| **Journal or conference** | Whatever the venue's policy requires, checked per submission. Where a statement is expected: which systems, what they contributed, how I verified, and that I retain full responsibility |
| **Thesis / GRS** | A stated position in the thesis, written to whatever university requires at the time of submission |
| **industry partner** | Whatever the agreement specifies. Where it is silent, raise it rather than assume permission |
| **Personal notes** | None |

**Where the standard is unclear.** Expectations in academic publishing vary by venue and are still settling. The default is not to wait for one: check the target venue's policy at submission, and where it is silent, disclose to the standard above regardless. Not knowing an expectation is my failure, not the institution's.

**Standing wording**, adapted per context:

> In preparing this work I used AI assistance for [specific tasks]. All AI-assisted content was reviewed and verified by me. The final output reflects my own understanding, expertise and intended meaning, and I retain full responsibility for its accuracy and presentation.

---

## 7. Review

Revisit when the tooling changes materially, when a venue or industry partner publishes a policy that contradicts anything above, or when I catch myself crossing a red line under deadline pressure — that last one being the signal the line is in the wrong place or the deadline is.
