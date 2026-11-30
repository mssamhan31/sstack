---
title: AI Declaration Templates
tags:
  - claude
  - config
  - ai-fluency
  - writing
type: config
status: active
created: 2026-09-04
updated: 2026-09-04
---

# AI Declaration Templates

> [!note] Scope
> Copy-paste declarations for the three places a statement is expected: a journal manuscript, a conference manuscript, and a code repository. Wording follows the disclosure position in "ai-delegation-map" §6 — specific, before being asked, minimum length that still discloses.
> Square brackets are the only thing to edit. Delete the task clauses that do not apply to the round you are submitting.

---

## Before you paste

Check the target venue's own author instructions at every submission; publisher policy is still moving. Where the venue is silent, use the generic wording in §1.4 rather than nothing.

One tension worth knowing about. You prefer not to name the model, but two of the four publishers require it: Elsevier's template has a `[NAME OF TOOL / SERVICE]` slot, and IEEE asks authors to "identify" the AI system used. Where the venue demands a name, name it — a declaration that withholds the tool is a non-compliant declaration, and specificity is the thing that reads as rigour in the first place. Everywhere else, "generative AI tools" is enough.

| Venue | Where it goes | Named tool required |
|---|---|---|
| Elsevier | Its own headed section, before the reference list | Yes |
| IEEE | Acknowledgment section | Yes |
| Springer Nature | Declarations, per journal instructions | Not specified |
| Wiley | At submission; in the manuscript where the journal directs | Not specified |
| Conference (generic) | Acknowledgements, one sentence | Usually not |
| Repository | README, `## AI use` section | No |

All four state that AI cannot be an author, and all four carve out plain spelling and grammar checking as not requiring disclosure. Everything you actually delegate — literature triage, table construction, consistency checking, structural shortening, editorial critique — sits above that line and does need declaring.

---

## 1. Journal manuscript

### 1.1 Elsevier

Their required heading and sentence structure, kept verbatim.

> **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process**
>
> During the preparation of this work the authors used [NAME OF TOOL] in order to [assist with literature triage; construct tables from the authors' own analysis outputs; check consistency of numerical values, terminology and cross-references; and provide comment-based editorial critique on structure and length]. The authors did not use this tool to generate original scientific content, introduce new information, or add references. After using this tool the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

### 1.2 IEEE

Goes in the Acknowledgment section. IEEE asks you to identify the system, name the sections it touched, and say at what level it was used.

> The authors used [NAME OF TOOL] to [triage literature, construct tables from the authors' own analysis outputs, and provide editorial critique on Sections [X]–[Y]]. No section of this article contains AI-generated text, figures or code. All AI-assisted output was verified by the authors, who take full responsibility for the content.

If a section does contain AI-written code or text, replace the second sentence with: *AI-assisted [code / text] appears in Section [X]; it was specified, reviewed and validated by the authors.*

### 1.3 Springer Nature / Wiley

No fixed template. Place under Declarations, or wherever the journal's instructions direct.

> During the preparation of this manuscript the authors used generative AI tools for [literature triage, table construction from the authors' own analysis outputs, consistency checking, and editorial critique]. No AI tool generated original scientific content or is listed as an author. The authors reviewed and verified all AI-assisted output and take full responsibility for the content.

### 1.4 Venue is silent

> The authors used generative AI tools for [tasks]. All AI-assisted output was reviewed and verified by the authors, who retain full responsibility for the accuracy and content of this work.

---

## 2. Conference manuscript

One sentence in the acknowledgements. Add the tool name only if the call for papers asks for it.

> The authors used generative AI tools for [literature triage, table construction and editorial critique]; all output was verified by the authors, who take full responsibility for the content.

---

## 3. Code repository

A `## AI use` section at the foot of the README. One paragraph, no separate file to maintain.

> ## AI use
>
> Parts of this repository were written with AI assistance against specifications written by the author. The methodology, the validation design and every reported number are the author's own, and all AI-assisted code was run against a known-good result before being committed. The author takes full responsibility for the contents of this repository.

---

## Task clause library

Slot these into the bracketed lists above; keep only what happened this round.

- literature search and triage
- table construction from the authors' own analysis outputs
- consistency checking of numerical values, terminology and cross-references
- comment-based editorial critique on structure and length
- shortening of Section [X], where the initial draft ran long
- spelling, grammar and clarity correction at sentence level
- code written to the authors' specification and validated against known-good results

---

## What these templates never claim

They never say AI generated scientific content, introduced information, or supplied references, because per the delegation map it does not. If a future round crosses that line, the declaration changes before the manuscript does — do not paste a statement that is more innocent than the work.

They also never say "the authors take responsibility" as a substitute for having verified. The verification protocol in the delegation map §5 is what makes the sentence true.

---

## Sources

Checked 4 September 2026.

- Elsevier, Generative AI policies for journals — https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals
- IEEE, Author guidelines for artificial intelligence (AI)-generated text — https://open.ieee.org/author-guidelines-for-artificial-intelligence-ai-generated-text/
- Springer Nature, Editorial policies (AI) — https://www.springernature.com/gp/policies/editorial-policies
- Nature Portfolio, AI editorial policy — https://www.nature.com/nature-portfolio/editorial-policies/ai
- Wiley, AI guidelines for researchers — https://authors.wiley.com/ethics-guidelines/index.html
