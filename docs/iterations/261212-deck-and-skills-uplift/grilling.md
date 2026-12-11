Size: medium

# Grilling — deck-and-skills-uplift

## Agreed decisions
1. **Branch:** New branch `deck-and-skills-uplift` off synced `main` (PR #2 was already merged).
2. **HTML Deck error:** Skip unknown error for now; add defensive guards in `template.html` (`history.replaceState` `try/catch` on `file://`, safe `dataset.section` fallback).
3. **Paper-figure examples:** Store 18 original synthetic `matplotlib` scripts + rendered PNGs under `1 - Operations/skills/paper-figure/examples/` (no copyrighted PDFs or local paths in git).
4. **HTML Deck defaults & count:** Light grey default background (`--panel`) with mandatory navy (`dark`) and new `orange` contrast slides; exclude ToC and section separator slides from the 3/5/9 main-slide count.
5. **External skills (`skills.sh`):** None installed in this iteration.
6. **Paper-figure visual taste (3 rounds):** Picked **1C** (Consulting direct-label bars + callouts), **2B** (high-density 2D heatmap), **3C** (clean horizontal issue/decomposition tree). Anti-patterns: no cluttered multi-panel walls (1A), no tiny fonts (1B), no basic default-matplotlib look (2A), no wordy boxes (3A). Standard: Nature Energy / Economist / McKinsey craft — strong hierarchy, 1–3 key messages, large legible Arial type, `html-deck` palette.

## Assumptions (low-risk, decided inline)
- Keep `photos/CREDITS.md` in repo for third-party licence compliance while removing photo credits from slide footers and appendix slides.
- Companion caption file saved next to each generated figure as `<figure_stem>_caption.txt`.
- Non-visual `data-step` chunks use crisp appear (no fade/slide); visualisations keep progressive draw/grow/count and allow perpetual-loop SVG where it explains a concept.

