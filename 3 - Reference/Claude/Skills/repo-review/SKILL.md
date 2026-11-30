---
name: repo-review
description: Review a PhD research repository - either a fast pre-push red-flag gate that checks for leaked secrets, real industry partner or customer data, local paths and unpublishable content, or a full publishability audit scoring documentation, notebooks, code, tests and licence against the repository standards. Use when the user asks to review, audit, check or score a repo, asks whether it is ready to publish or ready to push, asks to check for leakage or private data, or asks what is wrong with a repository. Read-only - never edits. Australian spelling. Do not use to fix what it finds - that is repo-tidy.
---

# Repository review

Read-only. This skill reports; it does not edit, commit or push. `references/repo-standards.md` is the rubric and this file is only the procedure for applying it — where they differ, the standards file wins.

Two modes, and they exist for different reasons. **Gate mode** answers one question: is there anything here that must not become public? It takes seconds and is meant to run before every push. **Audit mode** answers a slower question: is this repository publishable and not obviously bad? Ask which mode, and default to gate if the user mentions pushing, committing or leakage, audit otherwise.

## 1. Gate mode

The gate makes no quality judgements. A repository can be undocumented, untested and ugly and still pass, because the gate is about what must not go public, not about what is good.

1. Confirm the repository's public or private status from section 1 of the standards, or from `.ai/plan-*.md`. If it is neither in the register nor in a plan file, ask once.
2. Run the scan: `python <skill>/scripts/redflag_scan.py --repo <path>`. It covers tracked files, the staged diff and unpushed commit messages, and exits non-zero on any hit. Read its `--help` before passing options.
3. Adjudicate every hit. The script matches patterns; it does not understand context. For each hit, decide whether it is real, and where you cannot decide, say so.
4. Report and stop.

**Report format**, printed to the terminal, writing nothing to disk:

```
GATE: BLOCKED - 2 to resolve
  src/load_data.py:14   Databricks personal access token assigned to `token`
                        A live credential in a public repository. Move it to an environment variable.
  data/raw/zone_2024.csv   Real network data, 41 MB, tracked by git
                        Sourced from industry partner. Gitignore it and commit a synthetic fixture instead.
ASK: 1 unclear
  notebooks/03_results.ipynb:cell 12   Markdown cell names a supervisor and quotes feedback
                        Is this content you intend to publish?
```

Clear looks like `GATE: CLEAR` and one line saying what was scanned. Nothing else.

**The two failure modes, and they are not symmetric.** Missing a real leak is unrecoverable — a pushed secret is public the moment it is pushed, and rewriting history does not reliably undo it. Flagging something harmless costs a few seconds, but flag enough harmless things and the user starts clicking past the output, which is how the real leak gets through. So: never clear an ambiguous hit to keep the report short, and never pad the report with hits you know are fine. `nmi_col` as a column name, a synthetic fixture, "industry partner" inside the acknowledgement block, a citation to a supervisor's published paper — these are legitimate, and reporting them is the gate crying wolf. Suppressing a real one is worse.

**Never resolve a hit yourself.** Do not delete a file, rewrite a line, amend a commit or add to `.gitignore` on your own judgement in this skill. Report, ask, stop. Fixing is `repo-tidy`'s job and happens after the user has seen the finding.

## 2. Audit mode

Run the gate first. If it blocks, report that and stop — there is no point auditing documentation on a repository that cannot be pushed.

Then work through the standards in this order, gathering evidence before judging any of it:

1. Licence file present, MIT, correct year and holder.
2. Sponsor acknowledgement present and verbatim. Diff it against section 2 of the standards character by character; a paraphrase is a blocker, not a should-fix.
3. README against the ten sections in standards section 4. Test the quick start by reading it as a stranger would: are the commands complete, is the Python version stated, does the expected output appear?
4. Module and function documentation against standards section 6.
5. Notebooks against standards section 7. Check execution counts for order, headings for hierarchy, and cell 1 for the purpose block.
6. Abbreviations against standards section 5, mechanically: build the first-use table per artefact and check each short form against it.
7. Code quality — inconsistent naming, duplicated logic, dead code, hardcoded values that should be parameters, inconsistent units. Report the pattern once with two or three examples, not every instance.
8. Tests and continuous integration against standards section 8. Count the tests, read what each protects against, confirm the workflow runs.
9. Hygiene — `.gitignore`, pinned dependencies, no committed artefacts, `.ai/` ignored.

## 3. Calibration — the part that is easy to get wrong

The standard is **not bad and publishable**, not excellent. Standards section 9 defines the three bands; apply it as written and do not soften it.

The characteristic failure here is an unbounded list of individually true improvements. Every one of them is defensible, the list takes a day to work through, and the user stops reading it — which means the blockers at the top get lost with the taste notes at the bottom. Before writing a finding, ask two questions: would a competent reader opening this repository actually notice this, and is the thing being criticised currently broken or merely improvable? If the answer is no and improvable, it does not go in.

Concretely: a working, documented, consistent function is finished, even if you can see a neater way to write it. A README that covers the ten sections is finished, even if it could be more inviting. Three tests that catch the failures that happen beat nine that chase coverage, and asking for more tests when three good ones exist is not a finding.

Optional is capped at five items and may be empty. If the repository has no blockers and no should-fix findings, say so in one line and stop. Do not manufacture work to look useful.

Do not inflate in the other direction either. Many concrete visible defects means saying so plainly, band by band, with file and line references. That is the service.

## 4. Output

`.ai/review-<YYYYMMDD>.md`, created after confirming `.ai/` is in `.gitignore` — if it is not, add that one line and say so.

```
# Review - <repo> - <date>

Verdict: Publishable | Blocked by <n> items
<two or three sentences on what drove the verdict>

## Blockers (n)
## Should fix (n)
## Optional (n, max 5)
```

Every finding carries a file and line reference, one sentence on why it matters, and the minimum fix. No finding without a location. Findings that recur across many files are reported once as a pattern with two or three example locations and a count.

Close with the three things to do first. Not five, not ten — three, ordered by what unblocks publication soonest.

Tone: short sentences, issue first, no praise padding and no apology for the findings.
