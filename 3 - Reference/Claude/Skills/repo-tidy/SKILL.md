---
name: repo-tidy
description: Bring a PhD research repository up to standard by applying fixes - README, MIT licence, sponsor acknowledgement, module and function docstrings, notebook headings and purpose blocks, abbreviation expansion, dead code removal, tests and a GitHub Actions workflow. Use when the user asks to tidy, clean up, document, fix or polish a repo, add tests or continuous integration, or get a repository ready to publish. Works on a branch and never commits or pushes. Australian spelling. Do not use to find problems - that is repo-review; do not use to design a repository - that is repo-plan.
---

# Repository tidy

Applies the fixes. `references/repo-standards.md` is the specification and this file is only the procedure — where they differ, the standards file wins.

**The red line: edit form, never meaning.** Formatting, naming, docstrings, comments, headings, dead code, duplication, README, licence, sponsor block, workflow files and test scaffolding are edits, made directly. Anything that changes what a number is or how it is computed — a model, a metric, a feature set, a train and test split, a hyperparameter, a data transformation, a tolerance — is **methodology**. Methodology is proposed in the change log and never edited, however obviously wrong it looks. That line is not about capability; it is that every number reaching a thesis, a paper or an industry partner deliverable has to be the author's, and a silent improvement to a metric is indistinguishable from a corrupted result six months later.

If a fix requires a methodology change to be correct, stop and say so rather than making a partial edit that leaves the code inconsistent.

## 0. Ask first, once

1. Which repository, and is it public or private? Check the register in standards section 1 first and ask only if it is not there.
2. Scope: everything, or a named area — documentation only, notebooks only, tests only?
3. Is there a `.ai/plan-*.md` or a `.ai/review-*.md` to work from? If a review exists, work its blockers and should-fix findings and nothing else.
4. Notebook output policy for this repository, if no plan file states it: committed with outputs, or cleared.
5. Anything deliberately unfinished or intentionally unconventional that should be left alone.

## 1. Order of work

Not arbitrary. Each step depends on the one before it.

1. **Gate first.** Run `repo-review` in gate mode. If it reports anything, stop and resolve it with the author before touching anything else. Tidying a repository that cannot be pushed is wasted work, and a red flag can turn a documentation fix into a leak.
2. **Branch.** `git checkout -b tidy/<YYYYMMDD>`. Never work on `main`. Confirm the working tree is clean first; if it is not, stop and ask — uncommitted work is not yours to fold into a tidy branch.
3. **Licence and sponsor block.** Cheapest, and they are blockers. MIT with the creation year, then the acknowledgement verbatim from standards section 2.
4. **README.** The ten sections from standards section 4. Write the quick start last and verify it by running it.
5. **Module and function documentation.** Standards section 6. Header docstrings first, then public functions. Describe what the code does, read from the code — never from a name or an assumption about intent. Where the behaviour is not clear enough to document, that is a question for the author, not a guess.
6. **Notebooks.** Standards section 7. Structure and markdown cells before anything else; run top to bottom from a fresh kernel; apply the output policy.
7. **Abbreviations.** Standards section 5, mechanically, per artefact.
8. **Code cleanup.** Dead code, unused imports, inconsistent naming, duplicated blocks, hardcoded values that belong in a config, comments that restate the line below. `ruff check --fix` and `ruff format` first, then the judgement calls.
9. **Tests and continuous integration.** Standards section 8. Three to nine tests, with a fixture that is small and synthetic. Every test must fail if the thing it protects is broken — write it, break the code deliberately, watch it fail, restore. A test that passes against broken code is worse than no test.
10. **Re-run `repo-review` in audit mode** and report the delta: what was blocking, what is left.

## 2. What to leave alone

Working, documented, consistent code is finished. Do not refactor it because a neater form exists, do not rename for taste, do not restructure directories that are merely not how you would have done it, and do not add abstraction for a second case that does not exist yet. The bar is not bad and publishable, not excellent — standards section 9.

Do not touch: anything under `data/`; anything the author named as deliberately unfinished; commit history; `main`.

## 3. Output

The edited files on the branch, plus `.ai/tidy-<YYYYMMDD>.md`:

```
# Tidy - <repo> - <date>
Branch: tidy/<YYYYMMDD>

## Edits made
<grouped by category, one line each, with file paths>

## Proposed, not made
<every methodology item, with the file, what looks wrong, and why it needs the author>

## Still outstanding
<blockers and should-fix findings not addressed, and why>
```

The two lists stay separate and the second is never empty by omission — if a methodology concern was noticed and skipped, it goes in.

**No commit, no push.** The branch is left for the author to review with `git diff main`. Say so in one sentence at the end, along with the branch name and the file count, and stop.
