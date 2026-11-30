# Repository standards

Shared reference for `repo-plan`, `repo-tidy` and `repo-review`. Where this file and a skill body disagree, this file wins.

The bar throughout is **publishable and not obviously bad**, not excellent. Read section 9 before reporting anything.

## 1. The repository register

| Repository | Expansion | Status |
|---|---|---|
| PyNNLF | Python for Network Net Load Forecasting | Public |
| PyNRPF | Python for Network Reverse Power Flow | Public |
| PyNTLP | Python for Network Tariff to Load Profile | Public |
| PyNMDF | Python for Network Minimum Demand Forecast | Public |

All four are PhD work under `github.com/mssamhan31` and are public. **Not every repository under that account is public.** For any repository not in this table, ask once whether it is public or private and record the answer in `.ai/plan-<YYYYMMDD>.md`. Never infer it from the git remote — a private repository can be made public later, and the red-flag gate is what stands between those two states.

Publishability findings apply in full to public repositories. In a private repository the red-flag gate still runs and still reports, because private today is not private forever, but a hit is a warning rather than a blocker.

## 2. Sponsor acknowledgement

Verbatim, in every repository's `README.md` under `## Acknowledgements`, and in `CITATION.cff` where one exists. Do not paraphrase, reorder or abbreviate it.

> This project is part of Samhan's PhD study, supported by the University International Postgraduate Award (UIPA) Scholarship from university, the Industry Collaboration Project Scholarship from industry partner, the RACE for 2030 Scholarship, and the NSW Decarbonisation Innovation Hub (NSW Decarb Hub).

A missing or altered acknowledgement is a blocker.

## 3. Licence

MIT, in `LICENSE` at the repository root, with a `## Licence` section in the README pointing to it.

```
MIT License

Copyright (c) <year the repository was created> Samhan

Permission is hereby granted, free of charge, to any person obtaining a copy
...
```

The year is the year the repository was created, not the current year. Take it from `git log --reverse --format=%ad --date=format:%Y | head -1`. A repository without a licence file is a blocker.

## 4. README structure

The minimum that makes a repository publishable. Sections in this order; omit one only for a stated reason recorded in the plan file.

1. Title and a one-sentence description, with every abbreviation in the title expanded.
2. What problem it solves, and for whom.
3. Installation — exact commands, with the Python version stated.
4. Quick start — a worked example that runs, with the expected output shown.
5. Repository structure — an annotated tree, one line of intent per directory.
6. Data — where the data comes from, what is included, and what is deliberately not included and why.
7. Tests — how to run them.
8. Licence.
9. Acknowledgements — section 2, verbatim.
10. Citation — how to cite the work, and a `CITATION.cff` where the repository accompanies a paper.

A README that does not let a stranger install and run the thing is a blocker, however long it is.

## 5. The no-background-knowledge rule

Assume the reader knows nothing about the domain. Every abbreviation is expanded on first use **in each artefact separately** — the README, each module, each notebook — in the form `net load forecasting (NLF)`, and used in short form thereafter.

This includes the ones that feel obvious from the inside: PyNNLF, PyNRPF, PyNTLP, PyNMDF, NMI (National Meter Identifier), BTM (behind the meter), DER (distributed energy resources), PV (photovoltaic), MAPE (mean absolute percentage error), RMSE (root mean square error), CRPS (continuous ranked probability score), NSP (network service provider), LV (low voltage), TOU (time of use), AEMO (Australian Energy Market Operator).

Check it mechanically: scan each artefact for every short form, find its first occurrence, and confirm an expansion appears at or before that point. An unexpanded first use is a should-fix finding.

Domain terms that are not abbreviations get one clause of explanation on first use — a reverse power flow event, minimum demand, a load profile. One clause, not a paragraph.

## 6. Code documentation

Every Python module opens with a docstring in this order: purpose, inputs, outputs, key processing steps.

```python
"""Fit and evaluate net load forecasting (NLF) models on industry partner zone-substation data.

Inputs:  data/processed/zone_net_load.parquet - half-hourly net load, MW, per zone substation.
Outputs: results/model_scores.csv - one row per model per zone, with MAPE and pinball loss.
Key steps: load and validate, build lagged and calendar features, walk-forward split, fit, score.
"""
```

Every public function has a docstring giving arguments, return value and units. Units are stated wherever a number has one — MW, MWh, kV, minutes, half-hour intervals. A public function with no docstring is a should-fix finding; a module with no header docstring is a should-fix finding, and a blocker if the module is an entry point.

Comments explain why, not what. A comment restating the line above it is noise and is removed by `repo-tidy`.

## 7. Notebook structure

Where repositories usually fall down, so it is checked hardest.

- **Cell 1** is markdown: the notebook title, then a purpose block giving inputs, outputs, approximate runtime and prerequisites.
- **Headings are a real hierarchy** — one `#` for the title, `##` per stage, `###` beneath. No skipped levels, no heading used for emphasis.
- **Every `##` section opens with a markdown cell** stating what the section does and what it produces. One or two sentences.
- **No orphan cells** — no dead code, no cell kept because it was once useful, no commented-out block, no `print()` left from debugging.
- **Imports in one cell**, near the top, not scattered.
- **The notebook runs top to bottom** from a fresh kernel before commit. A notebook whose execution counts are out of order has not been run in order, and that is a should-fix finding.
- **Output policy** is declared per repository in `.ai/plan-<YYYYMMDD>.md`: committed with outputs if the notebook is meant to be read on GitHub, cleared if it is a working notebook. Never guessed. Mixed policy within one repository is a should-fix finding.

## 8. Tests and continuous integration

GitHub Actions, one workflow at `.github/workflows/ci.yml`, running on push and pull request: install, lint with `ruff`, then `pytest`.

Between three and nine tests. Not comprehensive — the ones that catch the failures that actually happen. Select in this priority order and stop when the repository is covered:

1. The package imports, and the command-line entry point runs with `--help`.
2. The main pipeline runs end to end on a small committed fixture and produces output of the expected shape and columns.
3. Each metric returns a known value on a hand-computed example.
4. Data loading rejects malformed input — wrong columns, wrong frequency, missing timestamps — rather than passing it through silently.
5. A known-good regression result is reproduced within a stated tolerance.

Coverage percentage is explicitly not a goal and is not reported. Fixtures are small and synthetic; a fixture derived from real network data is a red flag, not a test asset.

No tests at all is a blocker. Fewer than three is a should-fix finding.

## 9. Calibration — the bar

Findings go in three bands, reported separately, and the band matters more than the finding.

**Blocker** — must be fixed before this is public. A red-flag hit; no licence; missing or altered sponsor acknowledgement; a README that does not let a stranger install and run it; code that does not run; no tests.

**Should fix** — a reader would notice and think less of the repository. An undocumented public function; a module with no header docstring; a notebook without headings or a purpose block; an unexpanded abbreviation on first use; an obvious inconsistency in naming or units; fewer than three tests; a committed artefact that should be gitignored.

**Optional** — capped at five items, and may be empty. Everything else.

What is **not reported at all**: matters of taste; a rewrite proposed for something already adequate; an improvement to code that is working, documented and consistent; anything phrased as "could be more". The failure mode of an automated review is an unbounded list of individually true improvements that collectively waste a day, and a list you stop reading is worse than no list. A repository with no blockers and no should-fix findings is reported as publishable in one line, and no work is manufactured to look useful.

## 10. Red-flag patterns

Scanned by `repo-review` in gate mode against the working tree, the staged diff and unpushed commit messages. On any hit the skill stops and asks. It never edits, removes or clears a hit on its own judgement, and it never decides that an ambiguous hit is safe.

| Class | What to look for |
|---|---|
| **Secrets** | `.env` files; API keys, tokens, passwords, connection strings; Databricks personal access tokens (`dapi` followed by 32 hexadecimal characters); AWS keys; private key headers; anything assigned to a variable named for a secret |
| **Real network or customer data** | National Meter Identifiers (NMIs), customer or account identifiers, addresses, site names, coordinates; any file sourced from industry partner that is not already public; data files under `data/raw/` |
| **Local paths** | Windows drive letters, `<local path removed>`, the zID, `OneDrive - university`, `<local path removed>`, `/mnt/`, anything revealing the machine or the tenant |
| **Unpublishable prose** | Supervisor feedback and names in a critical context; meeting notes; Obsidian vault content; strategic or career planning; "why I am really doing this" motivation; embargoed or unpublished results; anything marked confidential or internal |
| **Repository hygiene** | Files over 10 MB; `.csv`, `.parquet`, `.xlsx`, `.pkl`, `.h5` tracked by git; notebook outputs containing data rows; `.ipynb_checkpoints`; virtual environment directories |

**Ambiguity is reported, not resolved.** A variable named `nmi_col`, a synthetic fixture, the word "industry partner" inside the acknowledgement block and a docstring mentioning a supervisor's published paper are all legitimate. Report the file, the line, the pattern and one sentence on why it might matter, then ask. A gate that flags everything gets ignored, and the one real leak goes through with the noise.

## 11. Toolchain

Python only. `pytest` for tests, `ruff` for linting and formatting, GitHub Actions for continuous integration. Dependencies pinned in `requirements.txt` or `pyproject.toml`, with the Python version stated in both the README and the workflow.

Australian spelling in all prose — README, docstrings, comments, notebook markdown. American spelling stays in code identifiers and in library names where it is part of the interface (`color=`, `normalize=`, `analyzer`).

## 12. Artefact location

Every artefact these skills produce goes to `.ai/` at the repository root, and `.ai/` is in `.gitignore`.

```
.ai/
  plan-<YYYYMMDD>.md
  review-<YYYYMMDD>.md
  tidy-<YYYYMMDD>.md
```

Nothing these skills produce is ever committed, and none of them runs `git commit` or `git push`.
