# Handoff: 261212-deck-and-skills-uplift

## Objective and status
Design approved for a **medium** iteration on branch `deck-and-skills-uplift` (off synced `main`). Ready for Build via `/build`.

## Completed work
- [grilling.md](grilling.md): 6 questions settled (including 3 visual taste rounds: 1C, 2B, 3C).
- [intent.md](intent.md): outcome, 6 checkable DoD items, out of scope.
- [spec.md](spec.md), [specs/paper-figure.md](specs/paper-figure.md), [specs/html-deck.md](specs/html-deck.md): full behaviour and editorial rules.
- [plan.md](plan.md): lanes A1/A2 (tests first), B (`paper-figure`), C (`html-deck`), D (integrate + gates).
- [261212_explainer.html](261212_explainer.html): approved design explainer deck (`?check` clean, all 7 slides visually verified).

## Durable decisions
- Store 18 original synthetic `matplotlib` scripts + PNGs + `_caption.txt` under `1 - Operations/skills/paper-figure/examples/` (no copyrighted PDFs or local paths in git).
- `html-deck` defaults to light grey (`--panel`) with mandatory `dark` (navy) and `orange` (navy text on orange) contrast slides, ToC (3–5 points, visible on arrival) + section dividers excluded from 3/5/9 count, crisp appear for text chunks, no slide photo credits (CC0/PD/Unsplash only).
- No `skills.sh` installs in this iteration.

## Unresolved blockers
None.

## Verification performed
- Cross-family rubberduck (`duck-sol`, 1 pass): 8 defects found and fixed in specs and plan.
- `261212_explainer.html`: `inline_photos.py` embedded cover photo; headless Chrome `?check` reported `no issues`; all 7 slides inspected.

## Next concrete action
Start a fresh session on branch `deck-and-skills-uplift` and type `/build`.
- Tests are written first by a fresh `test-writer` agent (`tdd` skill) in Lanes A1 and A2.
- Size is **medium** (ADR 0006): 1 cross-family reviewer (`review-astra` or `review-carbon`), one pass, no re-review, before user review.

## Suggested skills
- `/build` (`tdd`, `built-report`)
