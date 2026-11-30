---
name: phd-paper-review
description: Score a PhD paper or thesis chapter against the supervisor's master checklist and produce a calibrated PDF review report with a 0-10 score, a 7.0 release threshold and a ready-or-revise verdict. Use when the user asks to review, score, assess, grade or run the checklist on a draft, or asks whether a draft is ready to submit or ready for the supervisor. Australian spelling. Do not use for redlining a draft - that is phd-paper-editing.
---

# PhD paper review

Score a draft against `references/supervisor-checklist.md` and output the PDF report that section 5 of that file specifies. The checklist is the rubric; this file is only the procedure for applying it. Where they differ, the checklist wins.

This skill does not edit the document. It produces a report.

## 0. Ask first, once

1. **Review mode**: development draft, or final submission check? Default to development draft.
2. Target venue and any length or format limits.
3. Anything deliberately unfinished that should not be scored.

In development mode, do not penalise track changes left in the file, unresolved comments, IEEE or other venue-template placeholders, or document-editor artefacts, unless they interfere with understanding the content. In final mode, all of these score normally and are hard issues.

## 1. Gather evidence before scoring

Score only visible, concrete defects. So find them first, then score - never the reverse.

1. Convert to text for reading: `pandoc -t markdown --wrap=none draft.docx -o draft.md`.
2. **Check numbering and cross-references in `word/document.xml`, not in the converted text.** `SEQ` and `REF` fields render as empty or as stray literals after conversion, so a converted view invents defects that do not exist. Only a broken `REF`, a visible `Error! Reference source not found.`, a gap or repeat in the rendered caption numbers, or a mention that contradicts its surroundings is real.
3. **Count the field mechanics, they are scored.** How many captions are `SEQ`-numbered against how many are typed; how many in-text mentions are `REF` fields carrying `\h` against how many are typed; how many display equations sit in the standard borderless table. These feed checklist items 2.4 and 2.5, which now score them. `references/numbering-and-crossrefs.md` carries the rules and the fixed geometry.
4. **Count the citation grouping and paragraph-separation defects.** Separate brackets where one grouped bracket belongs, feeding item 2.3; manual line breaks, empty spacing paragraphs and a mixed separation convention, feeding item 2.8.
5. Build the evidence tables: acronym first-use table; terminology variant table with counts; every number in the abstract, tables, results and conclusion, reconciled; citation-to-reference matching; the first-person instance table from section 2a.
6. Record an exact quotation for every hard issue as you find it. A finding without a quotation does not go in the report.

## 2. Scoring calibration - the part that is easy to get wrong

The default failure of an AI reviewer is pessimism: inventing possible problems and marking down for them. The checklist forbids this explicitly.

- **No visible defect in a category means 9.5 to 10.0.** Not 8. Not "seems fine, 7.5".
- Do not downscore for a merely possible issue. If a claim is reasonably scoped and not plainly false, it is not an unsupported claim. If a term might be inconsistent but the meaning is stable, it is minor. If a cross-reference looks intact, it is intact.
- Vague or generic writing is softer than the hard categories unless the text is non-functional.
- A development draft that is substantively strong and needs only minor local cleanup can and should score 9.0 or above overall.
- Conversely, do not inflate. Many concrete visible defects means a low score, and saying so plainly is the service being provided.

Every score must be defensible by pointing at quoted text. Before finalising, re-read each score and ask what evidence supports it. If there is none, raise it to 9.5 or above.

## 2a. Applying checklist item 2.10 - impersonal voice

The rule, the replacement order, the scoring bands and the report section are all in `references/supervisor-checklist.md`, items 2.10, 5.3 and 5.6. Do not restate them here. What follows is only the method, which the checklist does not carry.

**Finding them.** Regex over the flattened `word/document.xml` text, not the pandoc markdown, so captions, table cells and footnotes are included. Match `\bwe\b`, `\bour(s)?\b`, `\bus\b`, `\bmy\b` case-insensitively, and `\bI\b` case-sensitively.

**Expect false positives on `I`.** `Table I`, `Fig. I`, Roman numerals and author initials in the reference list all match, and in an IEEE paper they usually outnumber the real hits - a raw count will overstate the problem several times over. Read every `I` match in context, discard them, and report the true count. Say in the report that the false positives were checked, so the number is trusted.

**Report the count with its spread.** Ten instances confined to one paragraph is a different problem from ten spread across the abstract, methods and conclusion, and the scoring bands in 5.3 assume you have said which.

**Note overlaps.** Where a first-person sentence also carries another defect - a terminology violation, a repetition - say so, so the author fixes both in one edit rather than touching the same sentence twice.

## 3. Report structure

Exactly as section 5.6 of the checklist specifies:

1. **Executive summary**: document name, review date, review mode, overall score, verdict against the 7.0 threshold, and two to four sentences explaining the verdict.
2. **Top 9 repeated mistakes scorecard**: score, short diagnosis, detailed recommendation for each of the nine.
3. **Section scorecards**: every subsection of checklist parts 2, 3 and 4, scored with recommendations. Item 2.10 is one of them.
4. **Findings by severity**: hard issues, semi-objective suggestions, subjective suggestions, kept separate.

For **every** hard issue: quote the exact problematic text, name the checklist item it violates, explain why it is a problem, and give the minimum necessary local fix. If there are no hard issues, say so explicitly.

Close with a **Release decision** page: overall score, threshold, verdict, and the five highest-priority fixes before supervisor submission.

Tone: precise, short sentences, issue first, no praise padding.

## 3a. Re-reviews

When scoring a draft this skill has reviewed before, read the previous report first and make the movement the spine of the new one.

- Open with a **what changed** table: category, previous score, new score, one line on what moved it.
- Give an explicit disposition for every previous hard issue - fixed, partly fixed, or not fixed - and count them.
- Flag anything the revision **introduced**. A fix that creates a new defect - a stray comma left behind a new semicolon, a paragraph style cleared rather than reset - is the most valuable thing a re-review finds, because nobody else is looking for it.
- If the rubric itself changed between rounds, report both numbers: the score on the old rubric and on the new one, so movement from the author's own work is not confused with movement from a new rule.

## 4. Verdict

One overall score, 0 to 10. Threshold 7.0. At or above: **Ready to release**. Below: **Do some revisions**.

The overall score is a judgement, not an average - the hard objective categories carry more weight than the subjective ones, because they are what a reviewer sees first. State in the executive summary what drove it.

## 5. Output

A PDF, written to `<local path removed><project>\<stem>_review_<YYYYMMDD>.pdf`. Infer `<project>` from the filename where it is obvious and ask once if it is not. Archive the input first, as in `phd-paper-editing` section 1: the review skill does not modify the draft, but the archive keeps the reviewed version identifiable after the author edits on.
