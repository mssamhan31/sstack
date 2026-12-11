# Spec: HTML deck uplift

## Files touched
- `1 - Operations/skills/html-deck/SKILL.md`
- `1 - Operations/skills/html-deck/template.html`
- `1 - Operations/skills/html-deck/photos/CREDITS.md`
- `1 - Operations/skills/html-deck/scripts/test_template.py` (new)

## Changes to `template.html`, `SKILL.md`, and `photos/CREDITS.md`

### 1. Remove slide-level photo attribution
- Remove the Appendix "Photo credits and licences" slide from `template.html`.
- Remove `figcaption` credit rules and appendix photo-credits requirements from `SKILL.md` (and remove `Photo: …` lines from example slides in `template.html`).
- Update `photos/CREDITS.md` so it stays as a repo-level licence ledger without instructing authors to add slide/appendix credits.
- Restrict credit-free decks in `SKILL.md` to CC0, public domain, Unsplash, Pexels, or original photos that do not require on-slide attribution (note that any CC BY image, if ever used, must still carry its required licence notice).

### 2. Mandatory Table of Contents + Section Separators
- **ToC slide:** Every deck includes an Agenda/ToC slide immediately after the cover slide (`split` layout with `.agenda`), listing **3 to 5 discussion points** (ideally 3, max 5) with **one point highlighted** (`li.now` + `.agenda-hl`). All entries and the highlight are visible on arrival (no extra click delay to see the agenda).
- **Section separators:** Every major section opens with a dedicated section divider slide (`dark divider` or `orange divider`) with big section number, title, and one-line preview.
- **Slide-count rule:** Main content slides remain 3, 5 or 9. Cover, ToC, section separators, and Appendix slides do **not** count toward the 3/5/9 limit.

### 3. Reframe as "Example slides" / layout catalogue
- Replace "template" slide-order framing in `SKILL.md` and `template.html` comments with **example slides / layout catalogue**: agents pick layouts per slide based on the message condition (comparison, process, single number, trend, hierarchy, decision) rather than copying slide order.
- Add an explicit variety rule: never use the same layout on two consecutive content slides.

### 4. Stronger background contrast (grey default + navy + orange)
- Change default `.slide` background from `--white` to `--panel` (`#F4F5F6`), with `.card` on default slides using `--white` (`#FFFFFF`) so cards lift cleanly off the page. Add `.slide.white` for slides that explicitly want a pure white canvas.
- Add a new `.slide.orange` contrast class (`background: var(--orange)`) using **navy (`#223041`) text** for WCAG-legible contrast on orange (never white text directly on `#F39A24`; reserve white text for navy-backed cards/badges), with adjusted chrome and `.slide.orange.divider` variant.
- Contrast rule in `SKILL.md`: every deck must vary page backgrounds for visual rhythm — default light grey for most slides, punctuated by `dark` (navy) and `orange` contrast slides (at least one `dark` and one `orange` slide per deck).

### 5. Animations: crisp appear + progressive visualisations + perpetual loops
- **Crisp appear for `data-step`:** Change `[data-step]` default from fade+translate to an instant, crisp appear (`visibility: hidden; opacity: 0; transition: none` → `.on { visibility: visible; opacity: 1 }`). Restore `visibility: visible` in BOTH `body.checking [data-step]` and `@media print` so `?check` and Ctrl+P show every chunk from step 0. Keep optional `data-anim="zoom"` only for explicit diagram accents, never default fade.
- **Keep slow progressive visualisation reveals:** Keep `.draw`, `.bar`, `.barh`, `.ring`, and `.count` progressive transitions intact when their step appears, and final state under `prefers-reduced-motion`.
- **Perpetual-loop SVG animations:** Document and provide reusable CSS loop helpers (`.flow`, `.pulse`, `.bob`, `.loop-draw`) so diagrams can use subtle perpetual SVG motion whenever it clarifies a concept, while respecting `prefers-reduced-motion`. Relax the "max 1 continuous animation" cap to purposeful, calm use.

### 6. Defensive JS guards in `template.html`
- Early-return cleanly when `slides.length === 0` before wiring navigation/steps, and report `no slides` in `?check` without throwing.
- Wrap `history.replaceState(...)` in `try { ... } catch (e) {}` so `file://` origins in strict browsers never throw a `SecurityError`.
- Guard `s.dataset.label || s.dataset.section || ''` so a slide missing `data-section` never renders literal `undefined`.
- Guard `tocItems[s]` before `.scrollIntoView(...)`.
