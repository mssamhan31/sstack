# Spec: Paper-figure skill and HTML deck uplift

Short index. Read a detail file only when you work on that part.

| Area | What it covers | Detail |
|---|---|---|
| Paper-figure skill | Visual grammar, `style.py` helper, caption `.txt` rule, and 18 synthetic examples | [specs/paper-figure.md](specs/paper-figure.md) |
| HTML deck uplift | Layout-catalogue framing, contrast backgrounds, ToC/dividers, animations, no photo credits | [specs/html-deck.md](specs/html-deck.md) |

## Behaviour in one paragraph
`paper-figure` gives agents a shared `matplotlib` theme (`html-deck` palette, Arial/sans-serif), a `save_figure_with_caption()` helper that always writes a companion `<stem>_caption.txt` beside the figure, and 18 runnable synthetic-data examples calibrated to Nature Energy / Economist / McKinsey editorial craft. `html-deck` reframes `template.html` as a pick-by-condition example-slide catalogue, switches content slides to a light grey default with mandatory `dark` navy and `orange` contrast slides, requires a 3–5 point ToC slide after the cover and section dividers between sections (excluded from the 3/5/9 count), removes end-of-deck photo attribution, switches `data-step` chunks to crisp appear while keeping progressive visualisation and perpetual-loop SVG animations, and adds defensive JS guards.

## Rules that apply everywhere
- Never commit private Obsidian content, local paths, university/employer names, or copyrighted images (text patterns checked by `.githooks/pre-push`; binary asset provenance verified manually during review).
- Keep `photos/CREDITS.md` in the repo for third-party licence records; restrict credit-free decks to CC0 / public domain / attribution-free photos.
- Every README stays ≤270 words.
- Australian spelling in prose and comments.

## Mockups
No standalone product UI; [mockup](../../../../1%20-%20Operations/skills/mockup/SKILL.md) produces `261212_explainer.html` during Design (this phase, before Build) for the one approval.
