---
name: phd-feedback-response
description: Turn supervisor or reviewer feedback into a classified register, a dependency-ordered plan and a comment-only marked-up draft. Use when the user says their supervisor sent comments, asks how to address reviewer feedback, asks what to do with a review or a decision letter, asks which comments matter most, or asks for a plan to revise a paper after feedback. Classifies by importance and difficulty, with MoSCoW for external reviewers. Never drafts prose, never applies track changes. Australian spelling.
---

# PhD feedback response

Feedback arrives as a pile. This skill turns it into a register, a plan ordered so nothing is done twice, and a draft marked up with what to change and where.

**This skill does not write the revision.** Samhan writes his own prose and keeps final responsibility for every word. It does not apply a single tracked change. Its two outputs are a plan and comments.

## 0. Ask first, once

1. Which round is this, and what is the deadline?
2. Who wrote each piece of feedback - supervisor, or an external reviewer or editor? This decides the classification, so it must be answered per source, not once for the pile.
3. Anything already decided, agreed or rejected, so it is not re-litigated.
4. The project name, if it is not obvious from the filename.

## 1. Inputs

Any of these, and several at once for one round: a `.docx` carrying comments and tracked changes, a reviewer email, a reviewer PDF, a journal decision letter. Read comments from `word/comments.xml`, not from a converted view, or anchored text is lost.

## 2. The register

Every discrete point becomes one row. A comment raising three things becomes three rows - this is the step that stops a buried request from being missed.

| ID | Source | Location | Feedback, verbatim | Type |
|---|---|---|---|---|

- **ID**: `S1..Sn` for the supervisor, `R1.1..` for reviewer 1, `R2.1..` for reviewer 2, `E1..` for the editor. Stable, and used everywhere afterwards.
- **Feedback, verbatim**: quoted exactly. Never paraphrased into the register - a paraphrase is where a misreading enters and never leaves.
- **Type**: content, method, evidence, structure, formatting, or reference.

## 3. Classification

**Importance** - High, Medium, Low. High means the paper is rejected, or is materially wrong, if this is not addressed. Not "the reviewer sounded annoyed".

**Difficulty** - High, Medium, Low, recorded as two separate columns so the reason is visible:

- **Hours**: the author's own time.
- **Dependency**: none, code re-run, new experiment, data access, a decision only the supervisor or a co-author can make, or something external.

A point needing two hours and nobody else is Low. A point needing two hours but a supervisor decision is Medium at best, because the clock is not the author's.

### Supervisor feedback

Importance and difficulty only. **No MoSCoW.** The supervisor's points are addressed or explicitly negotiated; they are not triaged away.

### Reviewer, editor and other external feedback

MoSCoW, **derived** by this fixed rule rather than judged case by case:

| MoSCoW | Rule |
|---|---|
| Must | Importance High, any difficulty |
| Should | Importance Medium, difficulty Low or Medium |
| Could | Importance Low, difficulty Low |
| Won't this round | Importance Low and difficulty High, or a dependency that does not resolve inside the revision window |

Every **Won't** row carries a one-line rebuttal for the response letter. A Won't with no rebuttal is an unanswered reviewer, which is worse than doing the work.

## 4. The plan

Buckets in this fixed order, because everything downstream is invalidated by a change upstream:

1. Code and analysis re-runs
2. Figure regeneration
3. Table regeneration
4. Literature to find - hand off to `phd-lit-search`
5. Manuscript edits - **the author writes these**
6. Response letter or response table

Within each bucket, order by how many downstream rows the item unblocks. Carry the register IDs through, so every plan line traces back to a quoted piece of feedback.

**High level only.** The key things, not every detail. A plan line says what to do and which rows it closes, not how to do it.

Say plainly if two rows conflict - reviewers contradict each other often - and put the conflict in front of the author rather than silently picking a side.

## 5. Outputs

Both to `<local path removed><project>\`.

### 5a. `<stem>_feedback-plan_<YYYYMMDD>.md`

The register, the classification, the MoSCoW where it applies, the dependency-ordered plan, and the **response-to-reviewers table**: ID, the point verbatim, the planned response, where in the manuscript it lands, status. That table is the draft of what goes back to the journal, so it is written to be edited rather than rewritten.

### 5b. `<stem>_commented_<YYYYMMDD>.docx`

The author's draft with new comments and nothing else.

- **New comments only.** Never a reply to an existing thread - the supervisor's threads are left exactly as they are.
- **No tracked changes.** Not one, anywhere.
- Author string `Samhan's AI - Claude`, verbatim, straight ASCII apostrophe.
- Anchor each comment on the specific text it concerns, not the whole paragraph.
- Roughly one comment per register row that needs a manuscript action. Rows closed entirely in code, figures or tables get no comment - they are in the plan, not the draft.
- Each comment names the register ID, says what to do and where - delete this, add a sentence here, move this paragraph to §III - and stops. **High level, key things only.** No replacement prose beyond a short phrase.

**Comments needing a citation** carry the author, the year, the study title and the verbatim relevant quotation. The source is verified through `phd-lit-search` first. **Never from memory, not even labelled as unverified** - `references/zero-hallucination-protocol.md` governs this and there is no exception for a comment.

Mechanics: `python <local path removed> unpacked/ "text"`, directory mode, as in `phd-paper-editing`.

## 6. The gate

```bash
python <local path removed> out.docx --original in.docx --author "Samhan's AI - Claude"
```

**Zero text difference, and zero revision marks authored by us.** A comment-only pass that changed one character has failed and is not delivered. Also confirm the file opens, the original comment set is intact and unmodified, and no existing thread has gained a reply.
