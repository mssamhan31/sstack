# Intent: Paper-figure skill and HTML deck uplift

## Outcome
Add a publication-grade `paper-figure` skill with 18 reusable synthetic examples and companion caption files, and upgrade `html-deck` for stronger visual contrast, layout variety, mandatory ToC/section dividers, crisp appear animations, and cleaner slides without end-of-deck photo attribution.

## Definition of done
1. `1 - Operations/skills/paper-figure/SKILL.md` exists and defines the visual grammar (`html-deck` palette, Arial/sans-serif, strong hierarchy, 1–3 key messages, anti-slop rules) and companion `<stem>_caption.txt` output rule.
2. `1 - Operations/skills/paper-figure/scripts/style.py` provides the shared `html-deck` matplotlib theme and `save_figure_with_caption()` helper, covered by passing `pytest` tests.
3. `1 - Operations/skills/paper-figure/examples/` contains 18 working Python scripts (`01_`–`18_`) plus their rendered PNGs and `_caption.txt` files, all generated cleanly with synthetic data and zero private paths or copyrighted assets.
4. `1 - Operations/skills/html-deck/SKILL.md` and `template.html` implement: no end photo-credits slide or `figcaption` credits, mandatory ToC slide after cover (3–5 points, one highlighted), mandatory section divider slides between sections, ToC/dividers excluded from the 3/5/9 main-slide count, light grey default background with `dark` (navy) and new `orange` contrast classes, "example slides" / layout-catalogue framing (no repetitive slide order), crisp appear for `data-step` chunks while keeping progressive visualisation animations and perpetual-loop SVG helpers, and defensive JS guards.
5. `1 - Operations/skills/README.md` lists `paper-figure`; `install.ps1` links it cleanly.
6. `pytest`, `ruff`, `gitleaks`, `.githooks/pre-push`, and `html-deck` `?check` + headless screenshots pass with zero issues.

## Out of scope
- Installing external skills from `skills.sh`.
- Committing raw journal PDFs, PDF crops, or Consulting Obsidian images/notes.
- Investigating the forgotten `html-deck` error beyond defensive JS guards.
