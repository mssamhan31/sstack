---
title: Claude skill build plan - PhD repository skills
date created: 2026-09-02
tags: [claude, skills, phd, repo, workflow]
type: plan
status: draft for review
---

# Repo skill build plan

Plan only. Nothing has been built. Correct this file and I will execute against it. Sibling to `00 - Skill build plan.md`, which covers the four writing skills; that file is unchanged.

## 1. Scope

Three skills, split by software development lifecycle stage, mirroring the writing family (`phd-prewriting` → `phd-paper-editing` → `phd-paper-review`). The heavy lifting sits in planning, so that review and tidy have less to find.

| # | Skill name | Job | Primary output |
|---|---|---|---|
| 1 | `repo-plan` | Before any code: what the repository is for, its structure, its documentation and test plan | `.ai/plan-<YYYYMMDD>.md` |
| 2 | `repo-tidy` | Apply fixes: documentation, notebook structure, licence, sponsor block, continuous integration, code cleanup | Edited files, plus a change log |
| 3 | `repo-review` | Two modes: a fast pre-push red-flag gate, and a full publishability audit | `.ai/review-<YYYYMMDD>.md` |

Decisions taken in the clarifying round, recorded so they are not relitigated: Claude Code only, never Cowork; three skills rather than one; artefacts written to a gitignored `.ai/` folder inside the repository; the red-flag scan matches generic patterns and asks on ambiguity rather than deciding; `repo-review` carries both the gate and the audit because a gate that is slow gets skipped.

## 2. What exploration found

**The existing five skills share a shape, and these three should follow it.** Frontmatter with a trigger-rich `description`; a stated red line in the first paragraph; a mandatory "Ask first, once" section; a calibration section addressing the way an artificial intelligence assistant characteristically fails at that task; a fixed output location; short sentences, tables over prose.

**The delegation map already answers the authorship question for code, and it answers it differently from writing.** Section 2 puts the writing of code lines with the assistant and keeps the specification, methodology, judgement and validation with you. So `repo-tidy` may edit code, unlike `phd-paper-editing`, which may only redline. What it may not do is change what the code computes: a change to a model, a metric, a feature set or a validation split is a methodology change and is a proposal, never an edit.

**Cowork is walled off by your global instructions, and this plan honours that.** These skills are built here as files and installed into Claude Code. Nothing in this session touches a repository.

**Your quality bar is a floor, not a ceiling, and that is the hardest thing to encode.** "Not bad and publishable" is a different instruction from "good", and the characteristic failure of an assistant reviewing a repository is to generate an unbounded list of improvements that are individually true and collectively a waste of your time. The calibration section in `repo-review` exists to stop that, and it is the part of this build most worth your correction.

## 3. Shared reference: `repo-standards.md`

One reference file, copied into all three skills, holding everything that is a fixed fact about how your repositories should look. The skills are thin procedures over it. Where a skill body and this file disagree, this file wins.

**Sponsor acknowledgement**, verbatim, in every repository's `README.md` under an `## Acknowledgements` heading, and in `CITATION.cff` where one exists:

> This project is part of Samhan's PhD study, supported by the University International Postgraduate Award (UIPA) Scholarship from university, the Industry Collaboration Project Scholarship from industry partner, the RACE for 2030 Scholarship, and the NSW Decarbonisation Innovation Hub (NSW Decarb Hub).

**Licence.** MIT by default, in `LICENSE` at the root, with a `## Licence` line in the README pointing to it. Any repository without one is a blocker finding.

**README structure**, the minimum that makes a repository publishable: one-sentence description; what problem it solves and for whom; installation; a worked quick-start that runs; repository structure as an annotated tree; data provenance and what is deliberately not included; how to run the tests; licence; acknowledgements; citation.

**The no-background-knowledge rule**, which applies everywhere and is checked mechanically. Every abbreviation is expanded on first use in each artefact — README, each module, each notebook — in the form `net load forecasting (NLF)`. This includes the ones you use daily: PyNNLF, PyNRPF, NMI, BTM, MAPE, pinball loss. An artefact-level abbreviation table is built by scanning for first use against every later use, the same mechanism `phd-paper-editing` uses.

**Module header rule.** Every Python module opens with a docstring giving purpose, inputs, outputs and key processing steps, in that order. Every public function has a docstring with arguments, return value and units. Units are stated wherever a number has one.

**Notebook rule**, and this is where the largest gap usually is. Cell 1 is a title and a purpose block stating inputs, outputs, runtime and prerequisites. Headings are a real hierarchy, `#` once then `##` per stage. Every `##` section opens with a markdown cell saying what the section does and what it produces. No orphan cells, no dead code, no cell that exists because it was once needed. Notebooks are run top to bottom before commit and either committed with outputs, if the notebook is meant to be read on GitHub, or cleared, if it is a working notebook — declared per repository in `.ai/plan-*.md` rather than guessed.

**Continuous integration baseline.** GitHub Actions, one workflow, running on push and pull request: lint, then between three and nine tests covering the things that would actually break. The test-selection heuristic, in priority order — the package imports; the main pipeline runs end to end on a small fixture and produces output of the right shape; each metric returns a known value on a hand-computed example; data loading rejects malformed input rather than passing it through silently; a known-good regression result is reproduced within tolerance. Coverage targets are explicitly not a goal.

**Red-flag patterns**, scanned by `repo-review` in gate mode. Secrets and credentials, including `.env` files, tokens, connection strings and Databricks personal access tokens. Real network or customer data — National Meter Identifiers (NMIs), customer identifiers, address or site data, anything sourced from industry partner that is not already public. Absolute local paths that expose your machine, drive letters or the OneDrive tenant. Internal or unpublishable prose — supervisor feedback, meeting notes, Obsidian vault content, strategic plans, "why I am really doing this" motivation, unpublished results tied to an embargo. Large or binary data files that should not be in version control. Anything matching is reported to you with the file, the line and the reason, and the skill stops; it never edits or removes on its own judgement, and it never decides that something ambiguous is safe.

## 4. Skill 1: `repo-plan`

Triggers on: plan this repository, set up a new repo, restructure this project, what should this codebase look like, plan the tests for this.

The heavy skill, and deliberately so. Its job is to make `repo-tidy` and `repo-review` cheap by settling the structure once.

**Ask first, once:** what the repository does, in one sentence, in your words; who reads it — a reviewer, a co-author, a future employer, industry partner, your future self; new repository or existing one being brought up to standard; what data it uses, where that data lives, and what may be published; the notebook output policy for this repository; whether it accompanies a paper, which determines whether `CITATION.cff` and a results-reproduction path are needed.

**Output:** a repository specification written to `.ai/plan-<YYYYMMDD>.md` — purpose and audience; the annotated directory tree; the module inventory with one line of intent each; the documentation plan naming what each README section will say; the test plan listing the three to nine tests with what each protects against; the data and publishability boundary, stating what is committed, what is gitignored and why; and the open questions left for you. No code is written until you have corrected this file.

## 5. Skill 2: `repo-tidy`

Triggers on: tidy this repo, clean up this code, document this repository, add tests, fix the documentation, get this ready to publish.

**The red line, stated at the top of the skill:** it may edit form, never meaning. Formatting, naming, docstrings, headings, dead code, duplication, README, licence, sponsor block, workflow files and test scaffolding are edits. Anything that changes what a number is or how it is computed — a model, a metric, a feature set, a split, a hyperparameter, a data transformation — is a proposal in the change log, never an edit. That line is the delegation map's methodology red line applied to a repository.

**Order of work**, because it is not arbitrary: run `repo-review` in gate mode first and stop if it finds anything; take a git branch, never work on `main`; licence and sponsor block; README; module and function documentation; notebook structure; code cleanup; tests and workflow; then re-run the review in audit mode and report the delta.

**Output:** the edited files, plus a change log grouped by category listing every edit and, kept separate, every proposal it declined to make itself. It does not commit and it does not push. You read the diff.

## 6. Skill 3: `repo-review`

Triggers on: review this repo, is this ready to publish, check before I push, check for leakage, audit this repository, score this repo.

**Gate mode** is the fast one, intended to run before every push and to take seconds. It scans the working tree, the staged diff and the commit messages against the red-flag patterns in `repo-standards.md`, and reports one of two things: clear, or a list of hits with file, line and reason. It makes no quality judgements at all — a repository can be badly documented and still pass the gate, because the gate is about what must not become public, not about what is good. On any hit it stops and asks; on anything ambiguous it asks rather than clearing it.

**Audit mode** is the full pass: red flags first, then licence and sponsor block, README completeness, module and function documentation, notebook structure, abbreviation expansion, code quality and consistency, tests and continuous integration, and repository hygiene — gitignore, dependency pinning, no committed artefacts.

**Calibration, and this is the section to correct if any is.** The standard is publishable and not obviously bad, not excellent. Findings are graded in three bands and the bands are reported separately: **blocker**, meaning it must be fixed before this is public — a red flag, a missing licence, a missing sponsor acknowledgement, a README that does not let a stranger run the thing, code that does not run, no tests at all; **should fix**, meaning a reader would notice and think less of the repository — an undocumented public function, a notebook without headings, an unexpanded abbreviation, an obvious inconsistency; and **optional**, which is capped at five items and may be empty. Anything that is a matter of taste, that would take a rewrite to fix, or that is a real improvement to something already adequate, is optional or is not reported. A repository with no blockers and no should-fix findings is reported as publishable in one line, and the skill does not manufacture work to look useful.

**Output:** `.ai/review-<YYYYMMDD>.md` in audit mode, with an exact file and line reference for every finding and a one-line verdict — publishable, or blocked by *n* items. Gate mode prints to the terminal and writes nothing.

## 7. File layout

Source of truth in the vault, matching the writing skills:

```
3 - References/Claude/Skills/
  01 - Repo skill build plan.md     <- this file
  repo-standards.md                 <- shared, copied into all three
  repo-plan/SKILL.md
  repo-tidy/SKILL.md
  repo-review/SKILL.md
```

In each repository, gitignored:

```
.ai/
  plan-<YYYYMMDD>.md
  review-<YYYYMMDD>.md
```

## 8. Installation

Claude Code only. Each skill folder is copied to `<local path removed><user>\.claude\skills\<skill-name>\`, which makes it available in every repository without per-project setup. No zip upload, because these must not appear in Cowork. Adding `.ai/` to `.gitignore` is a one-line step `repo-plan` performs on first run.

## 9. Build order

`repo-standards.md` first, since all three depend on it and it holds every fixed decision. Then `repo-review`, because it is the one with a real failure mode worth testing early — run it on PyNNLF and on PyNRPF, confirm the gate catches something it should and does not cry wolf, and confirm the audit's finding count is a list you would actually work through rather than an essay. Then `repo-tidy`, which consumes the review's output format. Then `repo-plan` last, which is written knowing what the other two found missing.

## 10. Assumptions — confirm or correct these

I have not verified any of the following and will not proceed on them unconfirmed.

1. Python is the only language that matters; GitHub Actions is the continuous integration platform; pytest is the test framework; ruff handles linting and formatting.
2. The MIT licence holder line reads `Copyright (c) <year> Samhan`, and the year is the year the repository was created, not the current year.
3. Repositories under `mssamhan31` are all public, and none has an embargo or an industry partner approval condition attached that would change what "publishable" means for it.
4. Your Windows user profile path is `<local path removed>`, taken from the paths in `phd-prewriting`.
5. PyNNLF and PyNRPF are the two repositories these skills are being built for first. I have not read either; every design decision above is from your stated requirements, not from your code.

## 11. What is needed from you

Correct this file, confirm or correct section 10, and tell me whether the three-band calibration in section 6 sets the bar where you want it. Then I build in the order in section 9. Nothing else is outstanding.
