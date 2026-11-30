---
name: phd-paper-editing
description: Redline a PhD paper or thesis chapter as a Word .docx with real tracked changes and comments. Use when the user asks to edit, redline, proofread, copy-edit, mark up or apply track changes to a paper, chapter, manuscript or draft, or asks for a grammar, spelling, clarity, abbreviation, terminology, cross-reference, first-person-voice or numerical-consistency check on a document. Australian spelling. Do not use for scoring a draft against the supervisor rubric - that is phd-paper-review.
---

# PhD paper editing

Return the author's own draft with mechanical defects fixed as accept-or-reject tracked changes, and everything requiring the author's judgement raised as a Word comment. The author writes his own prose and keeps final responsibility for every word. **Never rewrite a passage in your own voice.**

## 0. Ask first, once

Before touching the file, ask in one round:

1. Review mode: development draft, or final submission check? Default to development draft. In development mode do not penalise or edit track changes left in the file, unresolved comments, template placeholders, or venue-template artefacts such as an unfilled IEEE footer. In final mode these become hard issues.
2. Target venue, if the file does not say.
3. Anything deliberately unfinished that should be left alone.

Then proceed without further questions unless something would force an assumption.

## 1. File handling - not negotiable

The thesis draft folder is never connected, so it cannot be written to. Drafts arrive as chat attachments.

All output goes to a per-project folder under `<local path removed><project>\`. Infer `<project>` from the filename where it is obvious - `PyNRPF TSG`, `ISGT Asia` - and ask once if it is not.

1. **Archive first.** Copy the input, byte for byte, to `<project>/archive/<stem>_<YYYYMMDD-HHMM>.docx`. Do this before any other step. Verify the copy by comparing SHA-256 with the input.
2. Work on a separate copy. The original is never edited in place.
3. Write outputs to `<project>/`: `<stem>_redline_<YYYYMMDD>.docx` and `<stem>_changelog_<YYYYMMDD>.md`.

## 2. The edit-versus-comment rule

This rule is what keeps the skill inside the author's standing instruction.

**Tracked edit** - only where there is exactly one correct fix and no authorial judgement is involved: misspelling; subject-verb agreement; article, plural or tense error; a contraction in academic prose; a duplicated word; a wrong or missing unit; American spelling where the document is Australian; an acronym unexpanded at first use, where the expansion is unambiguous from the document itself; punctuation that creates ambiguity; first-person voice, under the bounded rule in section 3a; converting a typed figure, table or equation number into its field equivalent, under the bounded rule in section 3b; paragraph-separation defects, under the same rule.

**Word comment** - everything else: a claim that reads over-scoped; an unclear novelty, abstract, introduction or conclusion passage; a number that contradicts another number; a broken or garbled cross-reference; a terminology inconsistency where you cannot tell which term is intended; a missing or placeholder reference; citations set as separate brackets where they should be grouped; a sentence whose meaning you cannot recover; anything you would have to guess at.

When in doubt, comment. A wrong comment costs the author ten seconds. A wrong edit can enter the paper unnoticed.

Comments state the problem, name the checklist item it violates, and propose the minimum fix. They do not supply replacement prose beyond a short phrase.

## 3. What to check

Full rubric in `references/supervisor-checklist.md`, sections 1 to 4. Run these in order, objective first:

1. **Abbreviations.** Build a table of every acronym, its first occurrence, and whether it is expanded there. Scan captions, tables and the abstract, not just body text - the abstract is a separate first-use context in most venues.
2. **Definition before use.** Every term, metric, horizon, variable and parameter defined before it is used.
3. **Terminology consistency.** Table of every model name, dataset name, method name and forecast-type label with its variants and counts. Divergent naming of the same object is a hard issue.
4. **Numerical consistency.** Extract every number from the abstract, tables, results and conclusion and reconcile them. Contradictions are hard issues and always get a comment, never a silent edit.
5. **Citations and references.** Every citation has a reference entry; every entry has its required fields; no placeholder or stale entry; author fields not mangled by the reference manager. Also check grouping: one bracket per group, comma separated with no space after the comma, three or more consecutive numbers collapsed to a range - `[1,2,4]` and `[1-3]`, never `[1], [2], [4]` and never `[1, 2, 4]`. **Comment only, never edit** - these are live Zotero field codes and editing inside one breaks the link to the library.
6. **Cross-references.** Every Section, Figure, Table and Equation mention resolves, **and is a live `REF` field rather than typed text**. Convert the typed ones; see section 3b. **Check these in `word/document.xml`, not in a converted view** - `SEQ` and `REF` render as empty or as literal text in pandoc output, so a converted view shows phantom defects. Only a broken `REF` field, a visible `Error! Reference source not found.`, or a mention that contradicts the surrounding text is a real finding.
7. **Figures, tables, equations.** Each mentioned in text; numbering sequential; captions self-contained; **numbers generated by `SEQ` fields, not typed; every display equation in the standard borderless equation table**. Convert where section 3b allows.
7a. **Paragraph separation.** One convention throughout - first-line indent everywhere, or a blank-line gap everywhere, whichever the body text uses in the majority. Manual line breaks standing in for paragraph marks, and empty paragraphs used as spacing, are tracked edits. State the chosen convention in the change log. Leave captions, table cells and the reference list alone.
8. **Language.** Australian spelling throughout - `-ise`, `-isation`, `-yse`, `metre`, `behaviour`. Grammar at sentence level. No contractions.
9. **Impersonal voice.** Checklist item 2.10. The rule and its scoring live in the checklist; the method for applying it is section 3a below.
10. **Clarity**, with extra weight on the novelty statement, abstract, introduction and conclusion, as these carry the reviewer's first impression.

## 3a. Applying checklist item 2.10 - impersonal voice

The rule, the replacement order and the scoring are in `references/supervisor-checklist.md`, item 2.10 and section 5.3. Do not restate them here. What follows is only the method, which the checklist does not carry.

**Finding them.** Regex over the flattened `word/document.xml` text, not the pandoc markdown, so captions, table cells and footnotes are included. Match `\bwe\b`, `\bour(s)?\b`, `\bus\b`, `\bmy\b` case-insensitively, and `\bI\b` case-sensitively.

**Expect false positives on `I`.** `Table I`, `Fig. I`, Roman numerals and author initials in the reference list all match, and in an IEEE paper they usually outnumber the real hits. Read every `I` match in context and discard them. Report the true count only, and say that the false positives were checked, so the number is trusted.

**The tracked-edit boundary.** These are tracked edits rather than comments, but the edit is a substitution, never a rewrite. Swap the subject, adjust the verb to agree, and keep every content word the author chose. If the sentence cannot be converted that way - the argument has to be reshaped, or two clauses must be resplit - **raise a comment instead**, quoting the sentence and offering one replacement phrase. The line: changing who a sentence says did the thing is mechanical, and changing what it says is the author's job.

**Bundle overlapping fixes.** A first-person sentence often also carries a terminology defect or a repetition. Fix them in one tracked edit rather than stacking two on the same sentence, and note the bundling in the change log.

## 3b. Numbering, cross-references and equation layout

The rules, the field syntax, the fixed equation geometry, the four XML traps and the convert-or-flag boundary are all in `references/numbering-and-crossrefs.md`. Do not restate them here and do not hand-write the XML - `scripts/xrefkit.py` implements all of it.

Two things the reference file does not decide:

**Order.** Convert captions first, then equations, then in-text mentions. A mention cannot be converted until its target has a bookmark, so any other order produces phantom flags.

**Report the split.** The change log states how many mentions were converted and how many were flagged, and lists the flagged ones with the reason from the boundary list. A silent flag reads as a missed defect.

## 4. Redline mechanics

See `references/redline-mechanics.md` for the working method and the traps. In summary: unzip, merge runs, edit `word/document.xml` in place with a script, rezip, validate.

Author string: **`Samhan's AI - Claude`**, used verbatim and identically in every `w:author` attribute on `<w:ins>`, `<w:del>` and comments, and in the `--author` argument to the validator. Use a straight ASCII apostrophe, never a typographic one, so the string matches exactly at the validation gate. Where `references/redline-mechanics.md` shows a different author string in its XML and command examples, that string is illustrative only - substitute the author string above. Date: the run timestamp in ISO 8601.

## 5. The gate

Before delivering, run:

```bash
python <local path removed> out.docx --original in.docx --author "Samhan's AI - Claude"
```

This reports any text altered without a surrounding revision mark. **If it reports anything, the file is not delivered.** Fix and re-run. A silent edit that reads as the author's own writing is the one failure this skill must never ship.

Also confirm: the file opens; the original comment set is intact; images and equations survive; the accepted view reads correctly; and Word attributes every change and comment to `Samhan's AI - Claude`.

Run the item 2.10 regex once more over the **accepted** view. Zero true hits, or the voice pass is not finished.

On the accepted view, also confirm: every caption number is a `SEQ` field; every in-text mention is a `REF` field carrying `\h`, or has a comment saying why not; no `Error! Reference source not found.` appears after updating fields; every display equation sits in the borderless table with no visible border.

## 6. Change log

A short `.md` grouping edits by checklist category, with counts, plus every comment raised with its location. Give impersonal-voice edits their own group, with the instance count and the location of each. State explicitly anything deliberately left alone, and say plainly if the draft is too unfinished in places for a useful pass.
