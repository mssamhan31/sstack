---
name: repo-plan
description: Design a PhD research repository before the code is written - purpose and audience, directory structure, module inventory, documentation plan, a three-to-nine test plan, and the boundary between what may be published and what may not. Use when the user asks to plan, scope, design, set up or restructure a repository or project, asks what a codebase should look like, asks how to organise a package, or asks what to test. Writes a specification to .ai/plan-<date>.md and no code. Australian spelling. Do not use to fix an existing repository - that is repo-tidy; do not use to check one - that is repo-review.
---

# Repository plan

The heavy skill. Its job is to settle the structure once so that `repo-tidy` and `repo-review` have little to find, and its output is a specification the author corrects before any code exists.

**This skill writes no code.** Not a module, not a function body, not a working example. It writes a specification: structure, intent, documentation plan, test plan and boundaries. A signature or a directory name in a plan is fine; an implementation is not. If the plan seems to require code to be legible, the plan is not finished.

`references/repo-standards.md` holds every fixed decision — sponsor block, licence, README structure, documentation and notebook rules, test heuristic, red-flag patterns. The plan applies those; it does not restate or renegotiate them.

## 0. Ask first, once

Ask all of these in one round, then proceed.

1. **What the repository does, in one sentence, in the author's words.** Not a paraphrase of the code.
2. **Who reads it** — a peer reviewer, a co-author, a future employer, industry partner, the author in two years. This decides how much explanation the README carries, and it is the question most often skipped.
3. **New repository, or an existing one being brought up to standard.** If existing, read it before proposing anything.
4. **Public or private**, and whether any industry partner approval or embargo applies. Check standards section 1 first — the four PhD repositories are public — and ask only if it is not in the register.
5. **Data**: what it uses, where it lives, what is synthetic, what may be published, and what must never be committed.
6. **Notebook output policy**: committed with outputs, or cleared.
7. **Does it accompany a paper?** If so it needs `CITATION.cff` and a documented path from raw input to the figures in the paper.

If a scoping note already exists — a plan file, a task note, an earlier repository this one follows — read it and ask only what it does not answer. Do not relitigate a decision the author has locked, unless it contradicts itself or contradicts the data.

## 1. Work in this order

Purpose, then audience, then the publishability boundary, then structure, then tests. A directory tree invented before the boundary is settled will put data in the wrong place, and moving it later means rewriting history.

The boundary comes early for a reason: what may be published determines what can be committed, which determines how the code loads data, which determines what a test can use as a fixture. Repositories that leak usually leak because this was decided last.

## 2. Output

`.ai/plan-<YYYYMMDD>.md`, after adding `.ai/` to `.gitignore` if it is not there. These sections, in this order, and nothing else unless asked.

### 1. Purpose and audience

Two or three sentences. What the repository does, for whom, and what a reader should be able to do after finding it. Every abbreviation expanded, including the repository's own name. If the purpose cannot be stated this briefly, the project is not scoped yet, and that is the finding to report rather than a longer paragraph.

### 2. Publishability boundary

| What | Committed | Why |
|---|---|---|

One row per data source, credential, configuration file and result artefact. Every row is decided, none left blank. Name the synthetic fixture that stands in for each excluded real input, because a test plan that depends on data that cannot be committed is not a test plan.

### 3. Structure

An annotated tree, one line of intent per directory and per top-level file. Start from the conventional layout — `src/<package>/`, `notebooks/`, `tests/`, `data/`, `results/`, `docs/` — and depart from it only where this project genuinely has a distinct part, with the reason stated. Novel structure is a cost paid by every reader.

### 4. Module inventory

| Module | Intent, one line | Inputs | Outputs |
|---|---|---|---|

Intent only. No function bodies, no algorithms, no parameter values.

### 5. Documentation plan

What each README section will say, one line each, against the ten sections in standards section 4 — not the prose itself. Then the abbreviation list this repository must expand, drawn from standards section 5 plus anything specific to this project. Then the notebook inventory, with the purpose block for each stated in one line.

### 6. Test plan

Three to nine tests, chosen by the priority order in standards section 8.

| # | Test | What breaks if it is missing |
|---|---|---|

The second column is the point. A test whose failure mode cannot be named is not a test worth writing, and naming it is what stops a test suite drifting into coverage chasing. Name the fixture each test uses and where it comes from.

### 7. Open questions

What the author has to decide before code is written. Left visibly empty rather than filled with a guess. If this section is long, that is the finding.

## 3. After the plan

Stop. The plan is corrected by the author before implementation begins, and it is the reference `repo-tidy` and `repo-review` read afterwards. Do not offer to start the code in the same turn — the point of the split is that the specification is settled first.
