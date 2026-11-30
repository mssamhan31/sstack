# Supervisor Review Checklist + AI Review Instruction

## 1. Top 9 repeated mistakes

- [ ] **Undefined acronym**: every abbreviation is spelled out at first use.
- [ ] **Definition after use**: every term, metric, forecast type, horizon, variable, or parameter is defined before it is used.
- [ ] **Inconsistent terminology**: the same concept is referred to by one term throughout.
- [ ] **Unsupported or over-scoped claim**: broad, strong, or comparative claims are cited and correctly scoped.
- [ ] **Reference problem**: no missing field, broken entry, stale source, or citation–reference mismatch.
- [ ] **Spelling**: no visible spelling error remains in the main text, captions, tables, or keywords.
- [ ] **Grammar**: sentence grammar is correct and does not impede reading.
- [ ] **Figure/table/equation handling issue**: numbering, labels, captions, and in-text mentions are complete and correct.
- [ ] **Numerical inconsistency**: values, units, percentages, symbols, and defaults match across text, tables, abstract, and conclusion.

---

## 2. Hard / objective checklist

### 2.1 Abbreviations and definitions
- [ ] Every acronym is spelled out at first use.
- [ ] No acronym appears before its definition.
- [ ] Every technical term is defined before use.
- [ ] Every metric is defined before interpretation.
- [ ] Every forecast-horizon label is explicitly defined.
- [ ] Every variable, symbol, and parameter is defined when introduced.

### 2.2 Claim support and scope
- [ ] Every nontrivial factual claim has support.
- [ ] Strong words such as *novel*, *first*, *best*, or *superior* are justified or softened.
- [ ] Global claims are not supported only by local examples unless explicitly scoped.
- [ ] Interpretation is not written as fact.
- [ ] Causal wording is not used unless evidence supports causality.

### 2.3 References and citations
- [ ] Every citation has a matching reference entry.
- [ ] Every reference entry has the required fields.
- [ ] Citation style is consistent.
- [ ] Reference style is consistent.
- [ ] URLs, DOIs, years, authors, and titles are valid and complete.
- [ ] No stale or placeholder reference remains.

### 2.4 Internal cross-references
- [ ] Every section reference is correct.
- [ ] Every figure reference is correct.
- [ ] Every table reference is correct.
- [ ] Every equation reference is correct.
- [ ] Reference style is consistent: `Section`, `Figure`, `Table`, `Equation`.
- [ ] No broken hyperlink or placeholder cross-reference remains.

### 2.5 Figures, tables, and equations
- [ ] Every figure and table is mentioned in the text.
- [ ] Numbering is sequential and unique.
- [ ] Labels match the object type.
- [ ] Captions are accurate and self-contained.
- [ ] Equation numbering is consistent.
- [ ] Tables and figures are readable at normal zoom.

### 2.6 Numerical, unit, and notation consistency
- [ ] Units are consistent.
- [ ] Number–unit formatting is consistent.
- [ ] Percentages match the underlying values.
- [ ] Reported results are consistent across sections.
- [ ] Thresholds, defaults, and horizons are numerically consistent.
- [ ] Symbols and notation are used consistently.

### 2.7 Terminology consistency
- [ ] One term is used for each recurring concept.
- [ ] Model names are written consistently.
- [ ] Dataset names are written consistently.
- [ ] Forecast-type labels are written consistently.
- [ ] Capitalisation of technical terms is consistent.

### 2.8 Submission hygiene
- [ ] No track changes remain.
- [ ] No comment bubbles remain.
- [ ] No placeholder text remains.
- [ ] No unresolved formatting artifact remains.
- [ ] Venue-specific requirements are met.

### 2.9 Language mechanics
- [ ] No visible spelling error remains.
- [ ] Grammar is correct at sentence level.
- [ ] Articles, plurals, and agreement are correct.
- [ ] Punctuation does not create ambiguity.
- [ ] Sentence structure remains readable without repair by the reviewer.
### 2.10 Impersonal voice
- [ ] No first-person pronoun appears anywhere: `we`, `I`, `our`, `ours`, `us`, `my`.
- [ ] The abstract, figure and table captions, table cells and footnotes are checked, not only body text.
- [ ] Each occurrence is replaced by an explicit non-human agent where one fits — `this paper`, `the experiment`, the method's own name.
- [ ] Filler frames carrying the first person are deleted rather than converted — `we can see that X` becomes `X`.
- [ ] Passive voice is used only where no agent noun fits, and is not the default replacement.
- [ ] Apparent `I` matches from `Table I`, Roman numerals and author initials in the reference list are discarded before the count is reported.
---


## 3. Semi-objective checklist

### 3.1 Clarity
- [ ] Each sentence expresses one clear point.
- [ ] Ambiguous pronouns are avoided.
- [ ] Important distinctions are explained, not only named.
- [ ] The reader does not need to guess missing logic.

### 3.2 Logic and order
- [ ] Background appears before method-specific detail.
- [ ] The order of comparison is easy to follow.
- [ ] Cause, result, and implication appear in a sensible order.
- [ ] Section openings orient the reader.

### 3.3 Concision and relevance
- [ ] Generic background is minimized.
- [ ] Repetition is removed.
- [ ] Common knowledge is condensed or cited.
- [ ] The main contribution gets more space than textbook material.

### 3.4 Reproducibility communication
- [ ] The setup is clear enough for a reader to understand what was done.
- [ ] Data choices that materially affect results are stated.
- [ ] Validation design is clear.
- [ ] Limitations are explicitly stated where needed.

---

## 4. Subjective checklist

### 4.1 Contribution framing
- [ ] The paper states exactly what it contributes.
- [ ] The contribution is specific to this paper, not generic to the field.
- [ ] Practical significance is visible.

### 4.2 Readability
- [ ] The manuscript is easy to follow without rereading.
- [ ] Figures/tables appear where they help most.
- [ ] Dense passages are broken up where needed.

### 4.3 Reviewer confidence
- [ ] The manuscript sounds careful rather than overstated.
- [ ] Limitations are acknowledged credibly.
- [ ] The overall scope feels controlled and defensible.

---

## 5. AI review instruction — calibrated PDF report

Use this checklist as the scoring rubric.

### 5.1 Review mode
The user should specify one of the following review modes:

- **Development draft / non-final check**
- **Final submission check**

Default to **Development draft / non-final check** unless the user explicitly says this is the final submission version.

In **Development draft / non-final check**:
- do **not** penalise for track changes
- do **not** penalise for unresolved comments
- do **not** penalise for IEEE footer placeholders or similar venue-template placeholders
- do **not** treat document-editor artifacts as release blockers unless they interfere with content understanding

In **Final submission check**:
- score submission hygiene normally
- treat track changes, unresolved comments, and placeholders as hard issues

### 5.2 Core instruction
Review the draft strictly and literally, but score only on **visible, concrete defects**.

Do **not** rewrite the whole paper unless explicitly asked.
Suggest the **minimum necessary fix** for each issue.

Prioritise objective issues first:
1. abbreviations
2. references
3. cross-references
4. figures/tables
5. equation numbering
6. numerical consistency
7. definition-before-use
8. unsupported claims

Flag anything that clearly looks like a:
- placeholder
- unsupported claim
- stale reference
- broken cross-reference
- undefined acronym
- inconsistent term
- unclear scope

### 5.3 Scoring calibration
Be evidence-based. Do **not** downscore for a merely possible issue.

If no concrete problem is visible, use a high score.
For categories such as:
- inconsistent terminology
- unsupported or over-scoped claim
- reference problem
- broken internal cross-reference
- equation numbering
- numerical consistency

use **9.5 to 10.0** when there is **no obvious defect on the page**.

Treat **vague or generic writing** as softer than the hard categories unless the text is clearly non-functional.


Score **2.10 Impersonal voice** at full weight, with no cap, as its own subsection alongside the hard objective categories.

Do **not** fold it into 2.9 Language mechanics. The offending sentences are usually grammatical — this is a house style rule, not a correctness error — and scoring it in both places punishes the same defect twice.

Because the rule is a blanket ban, the score tracks how completely it is observed:

- zero true instances → **9.5 to 10.0**
- one to three → mid-to-high range
- ten or more, spread across several sections → the rule is not being observed at all, and the score belongs near **3.0**

State plainly in the executive summary whether 2.10 moved the verdict across the 7.0 threshold, and note that no instance of it affects a claim, a number or an argument.

A development draft can still score **9.0+ overall** if it is substantively strong and only needs minor local cleanup.

### 5.4 Required output format
Output a **PDF report**.

### 5.5 Required scoring rules
- Give **one overall score from 0 to 10**.
- Use **7.0 as the acceptance threshold**.
- If **overall score >= 7.0**, verdict = **Ready to release**.
- If **overall score < 7.0**, verdict = **Do some revisions**.

### 5.6 Required report structure

#### 1. Executive summary
Include:
- document name
- review date
- review mode
- overall score (0–10)
- verdict based on threshold 7.0
- short explanation of the verdict in 2–4 sentences

#### 2. Top 9 repeated mistakes scorecard
For each of the 9 items below, give:
- score from 0 to 10
- short diagnosis
- detailed recommendation

The 9 items are:
1. Undefined acronym
2. Definition after use
3. Spelling
4. Grammar
5. Inconsistent terminology
6. Unsupported or over-scoped claim
7. Reference problem
8. Figure/table/equation handling issue
9. Numerical inconsistency

#### 3. Section scorecards
Score **each subsection** of the checklist from 0 to 10 and give detailed recommendations.

Use these subsection groups:

##### Hard / objective
- 2.1 Abbreviations and definitions
- 2.2 Claim support and scope
- 2.3 References and citations
- 2.4 Internal cross-references
- 2.5 Figures, tables, and equations
- 2.6 Numerical, unit, and notation consistency
- 2.7 Terminology consistency
- 2.8 Submission hygiene
- 2.9 Language mechanics
- 2.10 Impersonal voice

##### Semi-objective
- 3.1 Clarity
- 3.2 Logic and order
- 3.3 Concision and relevance
- 3.4 Reproducibility communication

##### Subjective
- 4.1 Contribution framing
- 4.2 Readability
- 4.3 Reviewer confidence

#### 4. Impersonal voice

Include this section whenever the true instance count is non-zero. Give:

- the rule, in one sentence
- the true instance count, and a note that the `Table I` and author-initial false positives were checked and discarded
- a table with one row per instance: location, the sentence as written, and a suggested replacement with the pattern named in one clause

Order the suggested replacements by preference: explicit non-human agent, then deletion of a filler frame, then an imperative to the reader, then passive voice as a fallback only.

Warn once that stripping the first person out of a methods section tends to push the whole passage into passive voice, which some reviewers dislike as much as the supervisor dislikes `we`. Keep the passive count low across the suggestions.

Where a first-person sentence also carries another defect — a terminology violation, a repetition — say so, so the author fixes both in one edit.

#### 5. Findings by severity class
Separate all findings into:
- **Hard issues**
- **Semi-objective suggestions**
- **Subjective suggestions**

### 5.7 Mandatory handling of hard issues
For **every Hard issue**:
- quote the **exact problematic text**
- explain exactly **which checklist item** it violates
- explain why it is a problem
- suggest the **minimum necessary fix**
- keep the fix local; do not rewrite surrounding text unless required

If there are **no hard issues**, say so explicitly.

### 5.8 Strictness rules
- Be literal.
- Do not assume a defect unless there is visible evidence.
- If a claim may be unsupported but is reasonably scoped and not plainly false, do not heavily penalise it.
- If a term might be inconsistent but the meaning is still stable, treat it as minor.
- If a cross-reference appears intact, score it highly.
- If a number appears internally consistent, score it highly.
- If a figure/table/equation is handled correctly on the page, score it highly.

### 5.9 Preferred report tone
- precise
- short sentences
- issue-first
- no praise padding

### 5.10 Optional final page
Add a final page titled **Release decision** with:
- overall score
- threshold
- verdict
- the 5 highest-priority fixes before supervisor submission
