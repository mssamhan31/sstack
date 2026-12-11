---
name: html-deck
description: Build a deck as one self-contained HTML file, with the same navy, orange and grey look as phd-deck, a 16:9 slide stage, a contents sidebar, next/previous buttons, page numbers and a photo cover that animates in a loop. Each click reveals the next chunk of a slide, like PowerPoint build animations, and diagrams and charts can draw, grow or count up. Use when asked for an HTML deck, HTML slides, /html-deck, a stand-up or progress-update deck, a web or browser presentation, an animated deck, or a phd-deck in HTML instead of PowerPoint. Also use for any HTML output from another skill, such as a design explainer, a built report or a docs deck. Not for a product mockup or prototype.
---

## Non-negotiable (check every deck against this)

1. **Always copy [template.html](./template.html).** Never hand-write a deck or its CSS/JS from scratch, even for a quick stand-up.
2. **Always open with a cover slide** (`<section class="slide cover">`, or the `full` or `framed` variant) with a photo, kicker, claim title, project line, label and date.
3. **Agenda right after the cover, a divider before every section.** The agenda lists 3 to 5 discussion points (ideally 3), one highlighted. Each section opens with a `dark divider` or `orange divider` slide. Both the agenda and section dividers appear all at once on arrival (no `data-step` split).
4. **One small chunk per click.** Every content slide has 2–5 `data-step` chunks (max 6), each one idea. Chunks appear crisply, with no fade. No slide shows everything at once.
5. **Short, scannable text.** One-line action title (~45 characters); aim for ≤60 body words per content slide, using 2–5 word labels and chips over prose sentences.
6. **Visual-first priority and asymmetric hierarchy.** Prioritise high-visual, low-text layouts in this order: **Charts → Frameworks → Numbers → Process → Closers** (prefer geometric diagrams like 2x2 matrix, pyramid and storyline over text columns; use opener/closer layouts such as key message, photo + points and full-photo page last, only where a chart, diagram, number or process cannot carry the point). Prefer asymmetric splits (60/40, 1 hero + 2 supporting, wider highlighted card) over equal flat boxes, with one focal element in navy or orange. Include an icon, diagram or chart (24×24 viewBox, orange `#F39A24` stroke, width 2, about 34 px, no fill; reuse `#i-…` symbols). Keep icons plain, not decorative clip art. Photos are welcome where they help: see [Photos](#photos).
7. **Vary the page and the layout.** Most slides sit on the default light grey page; every deck has at least one `dark` (navy) and one `orange` slide. Never use the same layout on two content slides in a row.
8. **Before handing over:** the `?check` banner says "no issues", and you have looked at a screenshot of every slide at its last step (nothing wraps, overlaps or overflows).
9. **Present without `?check`.** `?check` is for testing only; it puts a banner on the slide. Give the user the plain file path or URL, and reload any shared browser tab without `?check` before handing over.
10. **Keep the floating controls.** The previous, next and full-screen buttons float over the slide, appear on mouse move and hide after 2 s, so the slide fills the screen. Do not put a fixed control bar under the stage.
11. **3, 5 or 9 main slides, never more than 9.** The cover, agenda, section dividers and appendix slides do not count. Detail that does not change the big picture, and decisions that hardly matter, go in an appendix section (`data-section="Appendix"`) after the main slides.
12. **Embed photos before handing over:** run `scripts/inline_photos.py` on the finished deck. Use only photos that need no on-slide credit (see [Photos](#photos)); decks carry no photo captions or credits slide.

# HTML deck

The [phd-deck](../phd-deck/SKILL.md) look, delivered as one HTML file. It still feels like PowerPoint: a 16:9 slide, a footer nav, page numbers and a next button. What changes:

- **Next reveals a chunk, not a page.** Each slide builds up one idea at a time. Earlier chunks stay at full strength.
- **Visuals move when it helps understanding.** Use line-draw, growing bars, count-up numbers and flowing arrows to explain something. Use motion wherever it helps explain, and as much as it helps, within the limits in [Motion catalogue](#motion-catalogue).

All HTML outputs from other skills (design explainer, built report, docs deck) use this skill. The one exception is a product mockup or prototype: see [mockup](../mockup/SKILL.md).

## Start from the example slides

Copy [template.html](./template.html) next to the deck's other files as `YYMMDD_<deck name>.html`. Its slides are **example slides, a layout catalogue**, not a storyline or a slide order to copy: each shows one layout and one page background, and its section label names the layout. For each slide of your story, pick the layout that fits the message (comparison, process, single number, trend, hierarchy, decision), delete the examples you do not use, and write your own content in the [running order](#running-order-and-headlines). Never use the same layout on two content slides in a row. **Never edit the `<style>` chrome or the `<script>` engine to fix one slide.** If the engine is wrong, fix it in the template here.

The output is **one self-contained file**: inline CSS, JavaScript and SVG, with no CDN, web fonts or external links. It opens offline and can be emailed. While drafting, photos are plain file paths; [scripts/inline_photos.py](./scripts/inline_photos.py) embeds them at the end. Keep the file under about 5 MB.

## Authoring model

The script draws the chrome: section label, header rule, footer rule, footer nav, active underline and page number. Authors write only this:

```html
<section class="slide" data-section="Results">
  <h2 class="headline">Error fell by a third on the hardest days</h2>
  <div class="content">
    <div class="card" data-step="1">…first chunk…</div>
    <div class="card" data-step="2">…second chunk…</div>
    <p class="source">Source: …</p>
  </div>
</section>
```

- `data-section` sets the section label and the footer nav entry. Nav entries appear in order of first use. Follow the [running order](#running-order-and-headlines): for a PhD update, `Update` first and `Discussion` last; otherwise `Context` first and `Decision` last; `Appendix` always comes after the main slides. An optional `data-label` overrides the section label text.
- `data-step="n"` makes an element appear on the nth click. Steps start at 1 with no gaps. Elements that share a number appear together. Elements without `data-step` are visible when the slide opens.
- A step appears crisply: no fade, no slide-in. Charts and diagrams inside it still draw, grow or count up (see [Motion catalogue](#motion-catalogue)). `data-anim="zoom"` is the one optional entrance, for a diagram accent such as a bubble; never use it for text.
- The cover is `<section class="slide cover">` and has no chrome: a black-and-white photo on the right under a navy tone, with brand curves that draw, fade and redraw in a loop. Variants: `cover full` (colour photo behind the whole slide) and `cover framed` (framed colour photo with an orange block). Examples of both are the last two slides of the template; delete them from a real deck. Keep the kicker, title, project line, label and date inside `cover-text`.

### Chunking rules

- One chunk is one idea that can be said in one breath: a card, a numbered point, one stage of a diagram or one series of a chart.
- Aim for 2 to 5 steps per slide. If a slide needs more than 6, split it into two slides.
- Order chunks so each one answers the question the previous one raises. Put the claim or takeaway last on the slide; it is what the audience sees longest.
- The fully built slide must read on its own. Print and PDF show every chunk at once.
- The headline is an **action title**: a full sentence that states the takeaway ("Error fell by a third on the hardest days"), not a topic ("Results"). It is visible from step 0.
- Every slide with a number, chart or claim ends with a `<p class="source">Source: …</p>` line.

## Slide layouts

The template catalogue is sorted by visual priority (**most visual, least text first**): **Charts → Frameworks → Numbers → Process → Closers** (with Cover and Agenda at slides 1–2 as mandatory scaffolding). Reach for charts and geometric diagrams first; fall back to text-heavier or opener/closer layouts only when the message genuinely needs them. Mix layouts in one deck and never repeat one twice in a row. Each has an example in the template, named by its section label.

| Layout | Priority / group | Use when the message is | Classes |
|---|---|---|---|
| **Agenda** (mandatory, slide 2) | Start | Where we are in the talk | `split` page; `agenda` list of 3 to 5 `li` (`no` + text in a `span`); `li.now` holds an `agenda-hl` bar; no `data-step`, so it all shows on arrival; optional `panel-art` photo in the navy panel |
| **C. Exhibit** | 1. Charts | One headline number or one exhibit | `exhibit-head` (`exhibit-no`, `exhibit-title`, `sticker`), the chart or `stats`/`stat` row, `callout` column with `huge` (`huge hl` for orange), `lead`, `callout-note` |
| **Line chart** | 1. Charts | A trend, with the part that matters lit | SVG line chart with `draw` curves (one per step), a tinted band, both axis titles, `legend`; `chart-side` callout with `huge` |
| **2x2 matrix** | 2. Frameworks | Ideas placed on two axes | SVG grid with one quadrant tinted, quadrant names, both axis titles, bubbles sized by a third measure (zoom in, staggered); `matrix-side` note |
| **Pyramid** | 2. Frameworks | Answer first, then reasons and support | SVG pyramid built top to bottom with `bar` blocks and row labels; `pyr-card` beside it |
| **B. Storyline** | 2. Frameworks | A multi-step argument, options to compare, or confidence levels | `tracker` (spans; `on` marks where you are; optional `sticker`), `tracker-body` SVG issue tree with Harvey balls, `takeaway` bar (`<span>Takeaway</span><p>…</p>`) |
| **E. Options** | 2. Frameworks | Two or three options to compare | `opts` asymmetric flex row of `opt card` (`opt card hl` is wider and elevated in navy for the recommended option, with a `sticker`), `opt-row` lines with Harvey balls, then a `takeaway` |
| **A. Two-part + so what** | 2. Frameworks | One chart or list, plus what it means | `part-main` (left), `part-head` + `sticker`, `point` rows (`point-n`, `icon`, text) or `note` + chart, `steps`/`step` for a short process; `sowhat` navy sidebar with `sowhat-tag`, `sowhat-msg`, `sowhat-sub` |
| **Two columns** | 2. Frameworks | What we do and what it gives us | `twocol` with `tc-row` rows (`head` for the column titles); the left column is tinted |
| **Stat grid** | 3. Numbers | Up to 3 numbers that frame the problem | `stat-asym` (max 3 numbers): 1 dominant navy `stat-hero` card with `stat-num` (`count` span), `stat-delta` and inline SVG curve, beside 2 stacked `stat-mini` cards |
| **Progress rings** | 3. Numbers | Progress towards targets | SVG circles with `ring`, `pathLength="1"` and `style="--p:.72"`, a `count` tspan in the centre, labels below in `grid3` |
| **Process track** | 4. Process | A process told left to right | `track-wrap`: horizontal SVG pipeline with `flow` line and 4 numbered nodes (focal node orange with `pulse`), above `track-cards` of `track-card` (`hl` for focus), 2-word `track-chips` and `track-out` deliverable |
| **Cycle** | 4. Process | A loop of repeating steps | SVG ring of numbered nodes joined by `draw` arcs, current node orange with `pulse`; `phases` list beside it, the current `phase` holding a `phase-hl` bar |
| **Timeline** | 4. Process | Milestones over time | `tl`: SVG line with `draw` and dots (past grey, now orange with `pulse`, next hollow), `tl-cols` with `tl-date`, `tl-gap`, title, line (`past` greys a column) |
| **Section divider** (mandatory per section) | 5. Closers | A new part of the deck | `dark divider` or `orange divider` page; `divider-no` (big number), the headline as the title, one line in `.content`; optional `divider-lines` SVG; no `data-step`, so it all shows on arrival |
| **Key message** | 5. Closers | One billboard punchline to remember | `orange` page; `km-hero` centred `km-hero-rule` + short `km-hero-text` (≤12 words), then `km-hero-pills` row of 3 white `km-hero-pill` icon badges |
| **D. Photo + points** | 5. Closers | Context that a picture explains faster | `ctx` grid: `figure.photo` (or `photo framed`, with an orange block), then `point` rows |
| **Full-photo page** | 5. Closers | A pause or a big claim | `dark` page with `<div class="bg-photo"><img class="kb" src="…"></div>` first, then a `statement` |
| **Next steps** | 5. Closers | Asks with owners and dates | `asks`: `ask-head`, then `ask` rows (`ask-n`, title and line, `meta` owner, `meta` date) |

- Put the so-what, takeaway or callout in the last step.
- Icons: `<svg class="icon" viewBox="0 0 24 24"><use href="#i-ok"/></svg>`. Symbols in the template: `i-pin`, `i-db`, `i-merge`, `i-append`, `i-shield`, `i-alert`, `i-ok`, `i-flag`, `i-sun`, `i-ramp`, `i-target`, `i-home`, `i-people`, `i-bolt`. Harvey balls: `<svg class="harvey" viewBox="0 0 20 20"><use href="#h4"/></svg>` with `h0`, `h2`, `h4`, `h6` or `h8`.
- For anything else, use the basic classes below (`card`, `grid3`, `insight` …).
- To stagger motion inside a step (bars, lines, zoomed bubbles), give each `style="--d:.1s"` or `transition-delay:.1s`, `.2s` and so on. Text chunks need no stagger: they appear at once.

## Page backgrounds

Light grey (`--panel`) is the default, and cards on it are white so they lift off the page. Change the page for one slide with a class on its `<section>`:

| Class | Page | Use for |
|---|---|---|
| (none) | Light grey; cards white | Most slides |
| `white` | Pure white; cards turn grey | A chart or table that wants a clean canvas |
| `dark` | Navy; headline, text and footer turn light | Timelines, next steps, anything that should stand out |
| `orange` | Orange; headline, text, rules and icons turn navy | A key message, a decision, a second colour beat |
| `dark divider` / `orange divider` | Navy or orange with a big number | Opening each section |
| `split` | Navy panel on the left holding the title, grey on the right | The agenda, a photo beside a list |
| `dark` + `bg-photo` | Full photo under a navy tone | A pause or a big claim |

Vary the page for rhythm: mostly grey, punctuated by navy and orange. Every deck has at least one `dark` and one `orange` slide; keep each colour to about one slide in four so it keeps its effect. On orange, text is always navy: never put white text straight on orange (white on orange fails contrast). White text belongs on navy cards and badges.

## Photos

Any photo can be swapped in: point the `<img src="…">` at an image file, then run the embed script on the finished deck.

- **Ready to use:** [photos/](./photos/) holds CC0 and public-domain energy photos (solar farm, panels, wind farm, pylons). The template's `photos/…` paths work from any deck folder. Their licence record is [photos/CREDITS.md](./photos/CREDITS.md).
- **New stock photos:** download them first; never hotlink. Use only photos that need no on-slide credit: CC0 or public domain (for example from Wikimedia Commons), the Unsplash or Pexels licences, or your own photos. Record the author, licence and source in `photos/CREDITS.md` if the photo is worth reusing.
- **No credits on slides:** decks carry no photo captions and no credits slide. Avoid CC BY photos; if one is ever unavoidable, it must still carry the notice its licence requires.
- **Good photos:** real places and equipment that match the topic. No logos, no brand marks, no identifiable private people.
- **Embed:** `python scripts/inline_photos.py <deck.html>` shrinks each photo to 1600 px wide, saves it as JPEG and writes it into the deck. It refuses web links and missing files and changes nothing until every photo is found.
- The cover photo sits under a navy tone, so any photo looks on-brand. Pick one with a calm area on the left for the title, or use `cover framed`.

## Motion catalogue

Text chunks appear crisply. Visuals inside them move: the progressive helpers run once when their chunk appears (or when the slide opens, if they are not inside a step), and the perpetual loops run for as long as the slide is on screen.

| Class | On | Effect | Use for |
|---|---|---|---|
| `draw` + `pathLength="1"` | SVG path or line | Line draws itself | Arrows, connectors, time-series curves |
| `bar` / `barh` | SVG rect or div | Grows from base / left | Bar charts, progress |
| `count` | span (or SVG tspan) with final number as text | Counts up from 0 | Headline numbers, a stat grid |
| `ring` | SVG circle with `pathLength="1"` and `--p` | Fills to `--p` of a full circle | Progress rings, donut shares |
| `flow` (loop) | SVG path | Dashes move continuously | Feedback loops, data flowing |
| `pulse` (loop) | SVG shape | Gentle continuous pulse | One point of attention |
| `bob` (loop) | SVG shape | Floats gently up and down | A marker, a node that is live |
| `loop-draw` + `pathLength="1"` (loop) | SVG path | Draws, holds, fades, redraws | Brand curves, a repeating process |
| `kb` (loop) | img | Slow photo zoom | Cover and full-photo pages |

Stagger with `style="--d:.2s"`. Rules:

- Use perpetual loops wherever calm, repeating motion explains a concept (data moving through a pipeline, a cycle, the live point on a timeline). Keep them slow and purposeful; if a loop only decorates, drop it.
- Progressive motion lasts 1.2 s or less. Nobody should wait for a chunk.
- Draw diagrams and charts as inline SVG with real data. Do not use screenshots of charts. Use a GIF or video only when the user supplies one, and it must have a static fallback for print.
- Equations: render to SVG or PNG and embed them, as in phd-deck.
- `prefers-reduced-motion` turns all motion off. Do not override it.

## Visual system

These come from phd-deck. A 1280 × 720 px stage equals 13.333 × 7.5 in at 96 px per inch, so all phd-deck positions convert directly (1 pt = 1.333 px).

- Colours: only the tokens in `:root`, the phd-deck palette plus white. Orange is an accent colour for text and marks; as a whole page it is the `orange` contrast slide, with navy text.
- Font: Arial only, including SVG text.
- Headline 42 px (31.5 pt) bold navy, one line, about 45 characters at most.
- Body 17 px (12.75 pt) slate. Use dense 15 px only when necessary.
- Content stays inside `.content` (y 155 to 651 px). Nothing goes over the footer rule.
- Every chart has a clear title on both axes, y as well as x, with units, for example "Net load (kW per home)" and "Time of day". Size axis titles to match the chart's own tick labels. If you crop one panel out of a multi-panel figure, the shared axis title is usually lost: put it back beside the panel in Arial (for example, a rotated span next to the image), not only in a caption.
- Classes to use: `card`, `card warm`, `label`, `title`, `emph`, `big`, `pill`, `insight`, `grid2`, `grid3`, `source`, plus the layout classes in [Slide layouts](#slide-layouts).

## Running order and headlines

- **PhD updates:** use the phd-deck running order: Cover, Agenda, Update, Body (one section per thread), Discussion. The Discussion slides must ask the audience to decide or answer something.
- **Everything else** (design explainers, built reports, docs decks): Cover, Agenda, Context, Body, Decision, Appendix. The Decision slide asks the reader to decide or check something.
- The agenda's 3 to 5 points are the sections; each section opens with a divider slide. A short deck can use 3 points with one divider each.
- The template's section names (Openers, Numbers, Process and so on) only group the examples. Real decks use the running order above.

In both orders, the main slides number 3, 5 or 9 (cover, agenda, dividers and appendix not counted), and the appendix holds the detail.

## Controls

The contents sidebar on the left lists every slide's headline by section and highlights the current one; click an entry to jump. T or the ☰ button toggles it; it opens by default on wide screens, remembers the reader's choice and hides in full screen. `?toc` or `?notoc` in the URL forces it. Right arrow, Space, Enter, Page Down or click: next chunk. Left arrow: back; going back from step 0 opens the previous slide fully built. Home and End jump to the first and last slide. F toggles full screen. The previous, next and full-screen buttons sit in a floating bar at the bottom: it appears when the mouse moves, stays while the pointer is on it, and hides after 2 s, so the slide uses the whole screen. Click a footer entry to jump to that section. The URL keeps `#slide.step`, so a refresh does not lose your place. Ctrl+P prints one slide per page with every chunk shown.

## Checks before delivery

1. Run `python scripts/inline_photos.py <deck.html>` so every photo is inside the file.
2. Open `file:///…/deck.html?check`. A banner lists headline overflow, content past the footer boundary, gaps in step numbers and photos not embedded. It must say **no issues**.
3. Step through every chunk in a browser. Look at each step, not only the last one.
4. Render each slide fully built and view it. Headless Edge works: `msedge --headless=new --window-size=1280,764 --virtual-time-budget=4000 --screenshot=<png> "<file-url>#<slide>.<last step>"`. Headless captures can freeze mid-transition. If a slide looks faded or half drawn, confirm it in a real browser before calling it a bug.
5. Print to PDF once. Each slide is one page and every chunk shows.
6. Use the phd-deck final checks: sources for every number, one active footer entry, consecutive page numbers, and no private paths or data in the file.
7. Check every chart in the screenshots: both axes have a readable title with units.
8. Count the main slides: 3, 5 or 9 (the `?check` banner does not count them). Leave out the cover, agenda, dividers and appendix.
9. Check the rhythm: agenda on slide 2, a divider per section, at least one navy and one orange slide, no layout twice in a row, no photo captions or credits slide.
