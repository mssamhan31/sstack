---
name: phd-prewriting
description: Plan a PhD paper, conference paper or thesis chapter before the prose is written - the contribution, a section outline with a page budget, high-level bullet points and proposed figures for each section, and an appendix holding the detail. Use when the user asks to outline, structure, plan or scope a paper or chapter, asks to restructure a draft before writing more, asks what order to write something in, asks whether an argument holds up, or asks what a reviewer would attack. An argument skeleton, figure and table plan, novelty pressure-test, writing order and citation gap list are available on request. Never drafts prose. Australian spelling.
---

# PhD prewriting

Everything before the writing. The deliverable is a plan the author writes from, never the writing itself.

**This skill does not draft prose.** Not a paragraph, not an abstract, not a topic sentence. Samhan writes his own papers and keeps final responsibility for every word. Outputs are outlines, skeletons, tables, questions and lists. A short phrase inside an outline entry is fine; a sentence written to be pasted into the paper is not. If the plan seems to demand prose, that is a signal the plan is not finished.

## 0. Ask first, once

1. **Mode**: blank page, or existing draft to restructure?
2. Target venue, page or word limit, and deadline.
3. The contribution in one sentence — the author's own words, not yours.
4. What already exists: results, figures, code, a PRD, an earlier paper this extends.
5. Anything locked and not open for restructuring.

If a scoping document already exists — a PRD, a locked-scope note, a supervisor agreement — read it first and ask only what it does not answer. Do not re-litigate decisions the author has already locked. Flag a locked decision only if it is internally contradictory or contradicts the evidence.

## 1. Mode A - blank page

The author has results and a contribution but no structure.

Work in this order, and do not skip ahead: contribution, then claims, then evidence, then sections. A structure invented before the claims are listed will be a template rather than an argument.

## 2. Mode B - existing draft

The author has prose that needs restructuring before more is written.

Reverse-engineer the current structure first: read the draft and write down what each section actually says, one sentence each, as it stands rather than as intended. Then compare that against what the argument needs. The gap between the two is the restructuring work, and showing both lists side by side is usually more persuasive than any recommendation.

Common failure to look for: sections narrating the work in the order it was done rather than the order that builds the argument. Experiments are run first, second, third; arguments are not made that way.

## 3. Output structure

Four headings, in this order, and nothing else unless asked.

### 1. Main novelty / contribution

The contribution, stated as the paper will claim it. Where a scoping document already locks the wording, use it verbatim rather than paraphrasing. Two or three sentences at most. If the contribution cannot be stated this briefly, the paper is not scoped yet and that is the finding to report.

### 2. Section outline and page budget

| § | Section | Pages |
|---|---|---|

Sections are derived from what the paper needs, with Introduction / Method / Results / Conclusion as the starting point - split or add where the paper genuinely has a distinct part, such as a problem formulation or an estimator section. The page budget must sum to the venue limit, figures and references included. On a short conference paper the budget is the design constraint, so it comes before the content.

No message column, no per-section summary sentence here. The content lives in section 3.

### 3. Section bullet points

One subsection per section from the outline, each in this format and no other:

**Images / tables proposed** - one line each: what it shows and what data it needs. Nothing if the section has none.

**Key bullet points** - **maximum 9 bullets and maximum 300 words per section.** Both caps are hard. High level only: the points the section must make, not how it will make them. A bullet that explains, derives, justifies or gives parameter values is too low level - move it to the appendix and leave the high-level bullet behind.

Bullets needing a citation carry a trailing `[cite]`. Nothing else is needed at this stage; support comes in a second pass, and `[cite]` is that pass's worklist. **Never invent a citation to fill the gap** - a fabricated source in a plan becomes a fabricated source in the paper.

### 4. Appendix

Everything stripped out of section 3 for being too detailed - derivations, parameter grids, metric definitions, scenario settings, working notes. Nothing is discarded to meet the caps; it moves here. Reference it from the bullet it came from so the author can find it.

## 4. On request only

Not produced by default. Produce one only when the author asks for it by name:

- **Argument skeleton** - every claim mapped to its support, with unsupported rows left visibly empty.
- **Figure and table plan** - consolidated across sections, with a data-exists column.
- **Novelty pressure-test** - the novelty claim stated, then attacked: what a hostile reviewer says, what evidence answers them, whether that evidence exists.
- **Recommended writing order** - ordered to reduce risk fastest rather than to match reading order.
- **Gap list** - the `[cite]` bullets rewritten as searchable questions for `phd-lit-search`, ordered by damage done if left unsupported.

One exception to "on request": if a scoping document makes a novelty claim conditional on work that has not been done, say so in section 1 in one sentence. That is a deadline risk, not analysis, and the author needs it whether or not they asked.

## 5. Output

Two files, both written to `<local path removed><project>\`, **not** the Obsidian vault. Infer `<project>` from the paper where it is obvious and ask once if it is not.

### 5a. The plan - `<paper>_plan_<YYYYMMDD>.md`

The four headings from section 3, and nothing else unless asked. It is a working document the author edits, so keep it scannable. Tables and bullets, not paragraphs. Frontmatter per the vault convention - title, date created, tags, type, status.

### 5b. The skeleton - `<paper>_skeleton_<YYYYMMDD>.docx`

The same plan as a Word file the author writes straight into, with all numbering machinery already working so no figure, table or equation number is ever typed by hand. Mechanics in `references/numbering-and-crossrefs.md`; `scripts/xrefkit.py` implements them.

- Every section heading from the outline, its page budget in a bracketed note that cannot be mistaken for text.
- The key bullet points, left exactly as they are in the plan.
- One placeholder per proposed figure - `[FIGURE - what it shows | data needed]` - followed by a real caption paragraph carrying a live `SEQ Figure` field inside its bookmark.
- The same for each proposed table, with `SEQ Table` in Roman.
- One borderless equation table per proposed equation, numbered by `SEQ Equation`, with `[EQUATION - what it states]` in the equation cell.
- Every mention of a figure, table or equation inside the bullets already written as a `REF` field with `\h`, so cross-referencing works from the first sentence.

**Still no prose.** The skeleton is bullets, placeholders and headings. Nothing in it is a sentence written to be kept.

No tracked changes and no comments - this is a new file, not a redline.
