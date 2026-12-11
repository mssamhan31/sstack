# Plan: deck-and-skills-uplift

## Outcome
Deliver the `paper-figure` skill (`style.py`, caption helper, 18 synthetic examples) and upgrade `html-deck` (grey default + navy/orange contrast, mandatory ToC/dividers, example-slide catalogue, crisp appear, perpetual SVG loops, no slide photo credits, defensive JS guards).

## Definition of done (from intent.md)
1. `paper-figure/SKILL.md` defines visual grammar, anti-slop rules, and `_caption.txt` rule.
2. `paper-figure/scripts/style.py` provides `PALETTE`, `apply_style()`, `save_figure_with_caption()`, covered by `pytest`.
3. `paper-figure/examples/` has 18 synthetic scripts (`01_`–`18_`) + PNGs + `_caption.txt`.
4. `html-deck/SKILL.md` and `template.html` implement all spec changes.
5. `1 - Operations/skills/README.md` lists `paper-figure`; `install.ps1` links it.
6. `pytest`, `ruff`, `gitleaks`, `.githooks/pre-push`, and `html-deck` `?check` + screenshots pass.

## Out of scope (from intent.md)
- External `skills.sh` installs; raw PDFs or Consulting images in git; debugging the forgotten `html-deck` error.

## Assumptions
- `matplotlib` and `PIL` are installed locally; `photos/CREDITS.md` stays in repo.

## Lanes
| Lane | Goal | Owned files | Test first | Depends |
|---|---|---|---|---|
| A1 | Failing `style.py` tests | `paper-figure/scripts/test_style.py` | Yes | — |
| A2 | Failing `html-deck` tests | `html-deck/scripts/test_template.py` | Yes | — |
| B | `paper-figure` skill + 18 examples | `paper-figure/SKILL.md`, `scripts/style.py`, `examples/**` | A1 | A1 |
| C | `html-deck` uplift | `html-deck/SKILL.md`, `template.html`, `photos/CREDITS.md` | A2 | A2 |
| D | Integrate, `skills/README.md`, checks | `1 - Operations/skills/README.md` | — | B, C |

## Integration and checks
Mandatory: `gitleaks`, `ruff check`, `pytest`, `.githooks/pre-push` (add `.pre-commit-config.yaml` if missing). Proof: test/lint logs, assembled fixture `?check` clean, headless screenshots, manual binary provenance check.

## Review
Size: medium. 1 cross-family reviewer (`review-astra` or `review-carbon`), one pass, no re-review.

## Risks
PNG repo bloat (keep compact ≤150 KB each); pre-push regex hits on generated files.

## Appendix
### Fast and final check commands
- Fast: `pytest "1 - Operations/skills/paper-figure/scripts/test_style.py"` and `pytest "1 - Operations/skills/html-deck/scripts/"`.
- Final:
  1. `python "1 - Operations/skills/paper-figure/examples/build_all.py"` (stages in temp dir, validates 18 decodable PNGs + 18 UTF-8 `_caption.txt` before replacing `examples/`).
  2. `pytest` (full suite: `style.py`, `inline_photos.py`, `template.html` structural/print/empty-deck checks).
  3. `ruff check .` and `gitleaks detect --no-banner`.
  4. `sh .githooks/pre-push` + manual binary provenance check on generated PNGs.
  5. Assembled 3-content-slide fixture deck (with embedded photos, ToC, section divider, grey/navy/orange contrast slides): `?check` says `no issues`, print-mode check shows all chunks, headless Edge screenshots inspected.
  6. Smoke-test `install.ps1` with a disposable `USERPROFILE` temp directory and assert all three `paper-figure` junctions resolve; then run live `.\install.ps1` once verified.

