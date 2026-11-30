---
title: PhD skill update plan
date created: 2026-09-03
tags: [claude, skills, phd, writing]
type: plan
status: done
---

# PhD skill update plan

Record of the five changes made on 2026-09-03. Decisions locked in section 10; files changed in section 11.

## 0. Sync check result

| Skill | Vault source | Uploaded | Verdict |
|---|---|---|---|
| phd-prewriting | 6,244 B | 6,244 B | identical |
| phd-paper-editing | 8,694 B + 3 refs | same | identical |
| phd-paper-review | 7,260 B + 1 ref | same | identical |
| phd-lit-search | 6,702 B + 1 ref | same | identical |
| phd-deck | 13,401 B | 10,757 B | **stale** |

The uploaded `phd-deck` is missing four rules you added on 2026-09-01: the `p:bg` slide-background copy with its assert, "never delete a slide, repurpose it", the 50-character headline-fit limit, the wrapped-height estimation constant, and the three matching release-gate checks. It gets re-zipped and re-uploaded in this pass.

Account note: `phd-paper-editing` and `phd-paper-review` are currently **plugin-backed** on your account; `phd-prewriting`, `phd-lit-search` and `phd-deck` are plain custom skills. Uploading a new zip for the two plugin-backed ones will sit alongside the plugin copy rather than replace it, so you will need to disable the plugin versions after upload or you will have two of each. Open point 10.4.

## 1. Feasibility spike - done, it works

I built a synthetic paper (two figures, one table, two display equations, in-text mentions of each) and ran the full conversion. Result: **all validations passed**, accepted view renders correctly, no borders visible on the equation table.

Proven mechanics:

- **Caption numbering.** `Fig. { SEQ Figure \* ARABIC }` and `TABLE { SEQ Table \* ROMAN }`, each field wrapped in a bookmark named `_Reffig<n>` / `_Reftab<n>`. Numbers renumber themselves when you insert a figure and press Ctrl+A, F9.
- **Equation numbering.** `( { SEQ Equation \* ARABIC } )` in the number cell, bookmarked `_Refeq<n>`.
- **Clickable cross-references.** In-text `Fig. 1` becomes `Fig. { REF _Reffig1 \h }`. The `\h` switch is what makes it a hyperlink that jumps to the figure.
- **Tracked.** Each replacement is `<w:del>` of the literal number followed by `<w:ins>` of the field, authored `Samhan's AI - Claude`. Inserted table rows carry `<w:trPr><w:ins/></w:trPr>` **and** run-level `<w:ins>` inside every cell - without the second one the validator reports the equation text as an untracked insertion. That trap goes in the reference file.
- **Cached results.** Every field carries its computed value between `separate` and `end`, so the document reads correctly the moment it opens, before you press F9.

Two schema traps found and recorded: `tblBorders` must precede `tblLayout` inside `tblPr`, and `<w:tab/>` is a sibling element, not a character, so any text-matching regex must flatten tabs itself or equation paragraphs will not match.

## 2. New shared reference file

`Skills/numbering-and-crossrefs.md`, copied into `phd-prewriting`, `phd-paper-editing` and `phd-paper-review` at zip time, exactly as `zero-hallucination-protocol.md` is now. It carries: the field syntax above, the bookmark naming convention, the equation table geometry, the two schema traps, the tracked-insertion trap, and the flag-instead-of-convert boundary.

### Equation table geometry (fixed)

Total width equals the text column. Borders `none` on all six sides. `tblLayout` fixed. Row height driven by content, cells vertically centred.

**Three cells, decided.** Two cells put the equation about 0.27 in left of true centre; the empty spacer fixes it.

| Cell | Width | Contents | Alignment |
|---|---|---|---|
| 1 | 800 dxa (0.55 in) | empty spacer | - |
| 2 | text width - 1600 dxa | the equation, OMML preserved as-is | centred |
| 3 | 800 dxa (0.55 in) | `(` + SEQ Equation + `)`, bookmarked | right |

Verified by rendering: equation on the true centre of the text column, number hard right, no visible border.

### When the skill converts, and when it flags

Converts, as a tracked change:

- a caption whose number is literal text, where the caption's position in the document matches the number
- an in-text `Fig. n`, `Figure n`, `Table N`, `Tables N and M`, `Eq. (n)`, `Equation (n)`, `(n)` where a matching caption or equation exists
- a display equation whose number is a literal `(n)` set off by a tab or by right-aligned text

Flags as a comment, converts nothing:

- a mention with no matching caption or equation, or a number out of range
- captions numbered out of order, or a duplicate number - renumbering silently would hide a real defect
- `the figure above`, `the previous table`, `the following equation` - positional references that a field cannot express
- an equation already inside a table, frame or text box with a layout I would have to guess at
- anything inside another author's tracked change

That boundary is the answer to your "if it is too difficult, just flag it": difficulty is not judged case by case in the moment, it is decided by this list.

## 3. phd-paper-editing - changes

1. Section 3 item 6 changes from *check* to *check, then convert*, pointing at the new reference file.
2. Section 3 item 7 gains: captions must be SEQ-numbered, not literal; equations must sit in the standard borderless table; both are converted where the list in §2 allows.
3. Section 2 (edit-versus-comment rule) gains one line to the tracked-edit list: converting a literal caption number or in-text mention into its field equivalent, since there is exactly one correct result and no authorial judgement. The flag list in §2 above is added to the comment side.
4. New section 3b, six lines, referring out to `references/numbering-and-crossrefs.md` rather than restating it.
5. Section 5 (the gate) gains three checks: every caption number is a SEQ field; every in-text mention is a REF field or has a comment explaining why not; the accepted view opened and F9-updated shows no `Error! Reference source not found.`
6. Section 1 and section 6 output paths change per §8.

## 4. phd-paper-review - changes

Smaller. The review skill reports, it does not edit.

1. Section 1 item 2 gains: report whether captions are field-numbered and whether in-text mentions are live REF fields, with counts.
2. It is **scored**, via new checkboxes under existing items 2.4 and 2.5. No new subsections, so the report structure in 5.6 is unchanged.
3. Output path per §8.

## 5. phd-prewriting - changes

The skill keeps its `.md` plan and gains a second deliverable.

**New output: `<paper>_skeleton_<YYYYMMDD>.docx`.** Built from the section outline, containing:

- every section heading from the outline, with its page budget in a bracketed note that is obviously not prose
- the key bullet points as bullets, left exactly as they are in the plan - **still no prose, that rule does not move**
- one placeholder block per proposed figure: `[FIGURE - what it shows | data needed]` followed by a real caption paragraph carrying a live SEQ field and bookmark
- the same for tables
- one borderless equation table per proposed equation, numbered by SEQ field, with `[EQUATION - what it states]` in the equation cell
- in-text mentions in the bullets already written as REF fields, so cross-referencing works from the first sentence you write

The point being that you never do the numbering by hand, at any stage.

## 6. New skill: phd-feedback-response

Name `phd-feedback-response`. Description written so it triggers on "my supervisor sent comments", "address the reviewer feedback", "what do I do with this review", and explicitly not on redlining or scoring.

### Inputs

Any of, and several at once for one round: a `.docx` carrying comments and tracked changes, a reviewer email pasted or attached, a reviewer PDF, a journal decision letter.

### Step 1 - register

Every discrete point gets an ID (`S1..Sn` supervisor, `R1.1..` reviewer 1, `R2.1..` reviewer 2), the feedback quoted **verbatim**, and its location in the manuscript. One row per point. A comment raising three things becomes three rows.

### Step 2 - classify

- **Importance** High / Medium / Low. High means the paper is rejected or materially wrong without it.
- **Difficulty** High / Medium / Low, from two inputs stated separately in the table: **hours of your time**, and **dependency** - code re-run, new experiment, data access, a decision only your supervisor or a co-author can make, or something external.
- **Supervisor feedback: importance and difficulty only, no MoSCoW.**
- **Reviewer and other external feedback: MoSCoW, derived** by this fixed rule, not by judgement in the moment:

| MoSCoW | Rule |
|---|---|
| Must | Importance High, any difficulty |
| Should | Importance Medium, difficulty Low or Medium |
| Could | Importance Low, difficulty Low |
| Won't this round | Importance Low and difficulty High, or the dependency does not resolve inside the revision window - carries a one-line rebuttal for the response letter |

Agreed 2026-09-03.

### Step 3 - dependency-ordered plan

Fixed bucket order, because this is what you asked for - upstream artefacts before the manuscript:

1. Code and analysis re-runs
2. Figure regeneration
3. Table regeneration
4. Literature to find (hands off to `phd-lit-search`)
5. Manuscript edits - **you write these, the skill does not**
6. Response letter or response table

Within each bucket, ordered by how many downstream items it unblocks. High level only: the key things, not every detail.

### Step 4 - outputs

**(a) `<stem>_feedback-plan_<YYYYMMDD>.md`** - the register, the classification, the MoSCoW where it applies, the dependency-ordered plan, and the response-to-reviewers table (ID, point verbatim, planned response, where in the manuscript, status). I have read your "include in preplan" as meaning the response table belongs in this plan file rather than as a separate deliverable. Confirmed 2026-09-03.

**(b) `<stem>_commented_<YYYYMMDD>.docx`** - your draft with new comments and nothing else.

- **New comments only.** Never a reply to your supervisor's comment thread.
- **No tracked changes at all.** Not one.
- Author `Samhan's AI - Claude`.
- Each comment is high level: what to do, and where exactly - delete this, add that here, move this paragraph.
- A comment that needs a citation carries author, year, study title and the verbatim relevant quotation. **The source is verified through `phd-lit-search` first.** Never from memory, even labelled - `zero-hallucination-protocol.md` is bundled with this skill for that reason.
- Roughly one comment per register row that needs a manuscript action. Rows handled entirely in code or figures get no comment.

### Gate

`validate.py out.docx --original in.docx` must report **zero text difference** and zero revision marks authored by us. A comment-only pass that changed a character has failed.

## 7. Workflow note

`3 - References/Claude/PhD writing workflow.md`, frontmatter per vault convention, no wikilinks. Your ten steps with the skill named at each:

| # | Step | Skill | AI allowed |
|---|---|---|---|
| 1 | Pre-write | `phd-prewriting` | yes |
| 2 | Write | none | **no** |
| 3 | Edit | `phd-paper-editing` | yes |
| 4 | Review | `phd-paper-review` | yes |
| 5 | Release to supervisor or journal | none | n/a |
| 6 | Plan the response | `phd-feedback-response` | yes |
| 7 | Update code, figures, tables | `repo-*` skills / Claude Code | yes |
| 8 | Write | none | **no** |
| 9 | Edit | `phd-paper-editing` | yes |
| 10 | Review | `phd-paper-review` | yes |

Plus a short paragraph on the loop: 6 to 10 repeats per round, and what the 7.0 review threshold means for when to stop.

## 8. Output path change - all skills

Every skill's output path moves from `05_Thesis\02b_AI Artifacts\` to:

```
<local path removed><project>\
```

with a per-project subfolder, e.g. `...\09_AI Artifacts\PyNRPF TSG\`. Archives go to `<project>\archive\`. Applies to `phd-prewriting` §5, `phd-paper-editing` §1, `phd-paper-review` §5, `phd-lit-search`, and the new skill. The skill asks for the project name if it cannot infer it from the filename.

## 9. Packaging and delivery

Sources updated in place under `3 - References/Claude/Skills/`, then re-zipped, both committed back to the vault. Zips to rebuild: `phd-prewriting`, `phd-paper-editing`, `phd-paper-review`, `phd-feedback-response` (new), `phd-deck` (stale). `phd-lit-search` only if the output path change touches it, which it does - so all six.

Each zip is verified after building by unzipping it and diffing against the vault source. You upload them under Customize > Skills as before.

## 10. Decisions locked, 2026-09-03

1. Equation table: **three cells**, spacer on the left for true centring.
2. Field-based numbering and cross-references are **scored**, under checklist items 2.4 and 2.5.
3. MoSCoW derivation rule: **as written in section 6**.
4. Account: there is exactly one skill of each name, no plugin duplicates. Uploading the zip replaces by name, as before. The vault stays the single source of truth.
5. Citation grouping: `[1, 2, 4]` non-consecutive with a space after each comma, `[1-3]` for three or more consecutive. Reference list moves to the **Journal of Constructional Steel Research** Zotero style, so the bibliography format changes too; `phd-lit-search` follows. Citations are live Zotero field codes, so the skills **comment only and never edit inside one**.
6. Paragraph separation: one convention throughout, chosen from whichever form is in the majority in the body text. Manual line breaks standing in for paragraph marks and empty spacing paragraphs are **tracked edits**. Captions, table cells and the reference list are left alone.
7. Checklist naming: no version suffixes. The live file is `supervisor-checklist.md`; superseded versions go to `Skills/archive/`.

## 11. What changed

New files:

- `Skills/supervisor-checklist.md` - the v4 checklist, renamed, with checkboxes added to 2.3, 2.4, 2.5 and 2.8
- `Skills/archive/supervisor-checklist-v4.md` - the superseded copy
- `Skills/numbering-and-crossrefs.md` - field syntax, equation geometry, four XML traps, convert-or-flag boundary, citation grouping, paragraph separation
- `Skills/scripts/xrefkit.py` - the implementation, verified end to end against a synthetic paper
- `Skills/phd-feedback-response/` - the new skill
- `3 - References/Claude/PhD writing workflow.md` - the ten-step loop

Edited: `phd-prewriting/SKILL.md` (docx skeleton, output path), `phd-paper-editing/SKILL.md` (sections 1, 2, 3.5, 3.6, 3.7, new 3.7a and 3b, gate), `phd-paper-review/SKILL.md` (evidence steps 3 and 4, output path), `phd-lit-search/SKILL.md` (citation grouping).

Rebuilt and verified: all six zips, each unzipped and diffed against its source.

## 12. Two things left for you

1. **Delete two stale files.** The desktop bridge could not mount the vault this session, so I could write files but not remove them. Delete `Skills/phd-paper-editing/references/supervisor-checklist-v4.md` and `Skills/phd-paper-review/references/supervisor-checklist-v4.md` - the renamed copy sits beside each of them.
2. **Upload the six zips** under Customize > Skills. Check once after the first upload that you have one `phd-paper-editing`, not two.
