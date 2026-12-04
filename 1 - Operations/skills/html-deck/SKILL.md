---
name: html-deck
description: Build a deck as one self-contained HTML file, with the same navy, orange and grey look as phd-deck, a 16:9 slide stage, a contents sidebar, next/previous buttons, page numbers and a photo cover that animates in a loop. Each click reveals the next chunk of a slide, like PowerPoint build animations, and diagrams and charts can draw, grow or count up. Use when asked for an HTML deck, HTML slides, /html-deck, a stand-up or progress-update deck, a web or browser presentation, an animated deck, or a phd-deck in HTML instead of PowerPoint. Also use for any HTML output from another skill, such as a design explainer, a built report or a docs deck. Not for a product mockup or prototype.
---

## Non-negotiable (check every deck against this)

1. **Always copy [template.html](./template.html).** Never hand-write a deck or its CSS/JS from scratch, even for a quick stand-up.
2. **Always open with a cover slide** (`<section class="slide cover">`, or the `full` or `framed` variant) with a photo, kicker, claim title, project line, label and date.
3. **One small chunk per click.** Every content slide has 2–5 `data-step` chunks (max 6), each one idea. No slide shows everything at once.
4. **Short text.** One-line action title (~45 characters); a card is a label, a title and one or two short lines.
5. **A visual on every main slide:** an icon, a diagram or a chart. Give each card or flow step a small inline line icon (24×24 viewBox, orange `#F39A24` stroke, width 2, about 34 px, no fill; reuse the template's `#i-…` symbols) or a simple diagram. Keep icons plain, not decorative clip art. Photos are welcome where they help: see [Photos](#photos).
6. **Before handing over:** the `?check` banner says "no issues", and you have looked at a screenshot of every slide at its last step (nothing wraps, overlaps or overflows).
7. **Present without `?check`.** `?check` is for testing only; it puts a banner on the slide. Give the user the plain file path or URL, and reload any shared browser tab without `?check` before handing over.
8. **Keep the floating controls.** The previous, next and full-screen buttons float over the slide, appear on mouse move and hide after 2 s, so the slide fills the screen. Do not put a fixed control bar under the stage.
9. **3, 5 or 9 main slides, never more than 9.** The cover and appendix slides do not count. Detail that does not change the big picture, and decisions that hardly matter, go in an appendix section (`data-section="Appendix"`) after the main slides.
10. **Embed photos before handing over:** run `scripts/inline_photos.py` on the finished deck, and credit every photo on an appendix credits slide.

# HTML deck

The [phd-deck](../phd-deck/SKILL.md) look, delivered as one HTML file. It still feels like PowerPoint: a 16:9 slide, a footer nav, page numbers and a next button. What changes:

- **Next reveals a chunk, not a page.** Each slide builds up one idea at a time. Earlier chunks stay at full strength.
- **Visuals move when it helps understanding.** Use line-draw, growing bars, count-up numbers and flowing arrows to explain something. Use motion wherever it helps explain, and as much as it helps, within the limits in [Motion catalogue](#motion-catalogue).

All HTML outputs from other skills (design explainer, built report, docs deck) use this skill. The one exception is a product mockup or prototype: see [mockup](../mockup/SKILL.md).

## Start from the template

Copy [template.html](./template.html) next to the deck's other files as `YYMMDD_<deck name>.html`. The template is a **layout gallery, not a storyline**: each slide shows one layout and one page background, and its section label names the layout. Keep the slides whose layouts suit your message, delete the rest, and write your own content in the [running order](#running-order-and-headlines). Vary the layouts across a deck; avoid a run of look-alike card slides. **Never edit the `<style>` chrome or the `<script>` engine to fix one slide.** If the engine is wrong, fix it in the template here.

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
- `data-anim` on a step sets its entrance. The default is fade up. Other values: `fade`, `left` or `zoom`.
- The cover is `<section class="slide cover">` and has no chrome: a black-and-white photo on the right under a navy tone, with brand curves that draw, fade and redraw in a loop. Variants: `cover full` (colour photo behind the whole slide) and `cover framed` (framed colour photo with an orange block). Examples of both are the last two slides of the template; delete them from a real deck. Keep the kicker, title, project line, label and date inside `cover-text`.

### Chunking rules

- One chunk is one idea that can be said in one breath: a card, a numbered point, one stage of a diagram or one series of a chart.
- Aim for 2 to 5 steps per slide. If a slide needs more than 6, split it into two slides.
- Order chunks so each one answers the question the previous one raises. Put the claim or takeaway last on the slide; it is what the audience sees longest.
- The fully built slide must read on its own. Print and PDF show every chunk at once.
- The headline is an **action title**: a full sentence that states the takeaway ("Error fell by a third on the hardest days"), not a topic ("Results"). It is visible from step 0.
- Every slide with a number, chart or claim ends with a `<p class="source">Source: …</p>` line.

## Slide layouts

Pick a layout per slide to suit the message. Mixing them in one deck is good. Each has an example in the template, named by its section label.

| Layout | Use when the message is | Classes |
|---|---|---|
| **A. Two-part + so what** | One chart or list, plus what it means | `part-main` (left), `part-head` + `sticker`, `point` rows (`point-n`, `icon`, text) or `note` + chart, `steps`/`step` for a short process; `sowhat` navy sidebar with `sowhat-tag`, `sowhat-msg`, `sowhat-sub` |
| **B. Storyline** | A multi-step argument, options to compare, or confidence levels | `tracker` (spans; `on` marks where you are; optional `sticker`), `tracker-body` SVG issue tree with Harvey balls, `takeaway` bar (`<span>Takeaway</span><p>…</p>`) |
| **C. Exhibit** | One headline number or one exhibit | `exhibit-head` (`exhibit-no`, `exhibit-title`, `sticker`), the chart or `stats`/`stat` row, `callout` column with `huge` (`huge hl` for orange), `lead`, `callout-note` |
| **D. Photo + points** | Context that a picture explains faster | `ctx` grid: `figure.photo` (or `photo framed`, with an orange block) with `figcaption` credit, then `point` rows |
| **E. Options** | Two or three options to compare | `opts` grid of `opt card` (`opt card hl` for the recommended one, with a `sticker`), `opt-row` lines with Harvey balls, then a `takeaway` |
| **Agenda** | Where we are in the talk | `split` page; `agenda` list of `li` (`no` + text in a `span`); `li.now` holds an `agenda-hl` bar as its own step; optional `panel-art` photo in the navy panel |
| **Section divider** | A new part of the deck | `dark divider` page; `divider-no` (big orange number), the headline as the title, one line in `.content`; optional `divider-lines` SVG |
| **Key message** | One statement to remember | `statement` (big text with an orange quote mark), then `facts` row of three `fact` items (icon + title + line) |
| **Stat grid** | Several numbers that frame the problem | `statgrid` of six `statbox` items: `icon`, `num` with a `count` span (`num hl` for orange), one line |
| **Progress rings** | Progress towards targets | SVG circles with `ring`, `pathLength="1"` and `style="--p:.72"`, a `count` tspan in the centre, labels below in `grid3` |
| **Chevron process** | A process told left to right | `chevrons` grid of four columns: `chev-head` (`hl` for the current step) and `chev-body`; `bottomline` under it |
| **Cycle** | A loop of repeating steps | SVG ring of numbered nodes joined by `draw` arcs, current node orange with `pulse`; `phases` list beside it, the current `phase` holding a `phase-hl` bar |
| **Timeline** | Milestones over time | `tl`: SVG line with `draw` and dots (past grey, now orange with `pulse`, next hollow), `tl-cols` with `tl-date`, `tl-gap`, title, line (`past` greys a column) |
| **Line chart** | A trend, with the part that matters lit | SVG line chart with `draw` curves (one per step), a tinted band, both axis titles, `legend`; `chart-side` callout with `huge` |
| **Pyramid** | Answer first, then reasons and support | SVG pyramid built top to bottom with `bar` blocks and row labels; `pyr-card` beside it |
| **2x2 matrix** | Ideas placed on two axes | SVG grid with one quadrant tinted, quadrant names, both axis titles, bubbles sized by a third measure (zoom in, staggered); `matrix-side` note |
| **Two columns** | What we do and what it gives us | `twocol` with `tc-row` rows (`head` for the column titles); the left column is tinted |
| **Next steps** | Asks with owners and dates | `asks`: `ask-head`, then `ask` rows (`ask-n`, title and line, `meta` owner, `meta` date) |
| **Full-photo page** | A pause or a big claim | `dark` page with `<div class="bg-photo"><img class="kb" src="…"></div>` first, then a `statement`; credit in the `source` line |

- Put the so-what, takeaway or callout in the last step.
- Icons: `<svg class="icon" viewBox="0 0 24 24"><use href="#i-ok"/></svg>`. Symbols in the template: `i-pin`, `i-db`, `i-merge`, `i-append`, `i-shield`, `i-alert`, `i-ok`, `i-flag`, `i-sun`, `i-ramp`, `i-target`, `i-home`, `i-people`, `i-bolt`. Harvey balls: `<svg class="harvey" viewBox="0 0 20 20"><use href="#h4"/></svg>` with `h0`, `h2`, `h4`, `h6` or `h8`.
- For anything else, use the basic classes below (`card`, `grid3`, `insight` …).
- To stagger items that share a step, give each `style="transition-delay:.1s"`, `.2s` and so on.

## Page backgrounds

White is the default. Change the page for one slide with a class on its `<section>`, so the deck can change colour part-way through:

| Class | Page | Use for |
|---|---|---|
| (none) | White | Most slides |
| `grey` | Light grey; cards turn white | A key message, options, a change of pace |
| `dark` | Navy; headline, text and footer turn light | Timelines, next steps, anything that should stand out |
| `dark divider` | Navy with a big orange number | Opening each part of the deck |
| `split` | Navy panel on the left holding the title, white on the right | Agendas, a photo beside a list |
| `dark` + `bg-photo` | Full photo under a navy tone | A pause or a big claim |

Use navy pages sparingly, about one in four slides, so they keep their effect.

## Photos

Any photo can be swapped in: point the `<img src="…">` at an image file, then run the embed script on the finished deck.

- **Ready to use:** [photos/](./photos/) holds openly licensed energy photos (solar farm, panels, wind farm, pylons). The template's `photos/…` paths work from any deck folder. Credits are in [photos/CREDITS.md](./photos/CREDITS.md).
- **New stock photos:** download them first; never hotlink. Use only CC0, public domain or CC BY photos from Wikimedia Commons, or photos under the Unsplash or Pexels licences. Record the author, licence and source in `photos/CREDITS.md` if the photo is worth reusing.
- **Good photos:** real places and equipment that match the topic. No logos, no brand marks, no identifiable private people.
- **Credit:** a `figcaption` under a content photo, and one row per photo on the appendix credits slide (`table.credits`).
- **Embed:** `python scripts/inline_photos.py <deck.html>` shrinks each photo to 1600 px wide, saves it as JPEG and writes it into the deck. It refuses web links and missing files and changes nothing until every photo is found.
- The cover photo sits under a navy tone, so any photo looks on-brand. Pick one with a calm area on the left for the title, or use `cover framed`.

## Motion catalogue

Motion helpers run when their chunk appears. If they are not inside a step, they run when the slide opens.

| Class | On | Effect | Use for |
|---|---|---|---|
| `draw` + `pathLength="1"` | SVG path or line | Line draws itself | Arrows, connectors, time-series curves |
| `bar` / `barh` | SVG rect or div | Grows from base / left | Bar charts, progress |
| `count` | span (or SVG tspan) with final number as text | Counts up from 0 | Headline numbers, a stat grid |
| `ring` | SVG circle with `pathLength="1"` and `--p` | Fills to `--p` of a full circle | Progress rings, donut shares |
| `flow` | SVG path | Dashes move continuously | Feedback loops, data flowing |
| `pulse` | SVG shape | Gentle continuous pulse | One point of attention |

Stagger with `style="--d:.2s"`. Rules:

- At most **one continuous animation** (`flow` or `pulse`) per slide. Everything else plays once. The cover is the exception: its `loop-draw` curves, slow photo zoom (`kb`) and pulse run for as long as it is on screen.
- Motion lasts 1.2 s or less. Nobody should wait for a chunk.
- Draw diagrams and charts as inline SVG with real data. Do not use screenshots of charts. Use a GIF or video only when the user supplies one, and it must have a static fallback for print.
- Equations: render to SVG or PNG and embed them, as in phd-deck.
- `prefers-reduced-motion` turns all motion off. Do not override it.

## Visual system

These come from phd-deck. A 1280 × 720 px stage equals 13.333 × 7.5 in at 96 px per inch, so all phd-deck positions convert directly (1 pt = 1.333 px).

- Colours: only the tokens in `:root`, the phd-deck palette plus white pages. Orange is an accent, not a body colour.
- Font: Arial only, including SVG text.
- Headline 42 px (31.5 pt) bold navy, one line, about 45 characters at most.
- Body 17 px (12.75 pt) slate. Use dense 15 px only when necessary.
- Content stays inside `.content` (y 155 to 651 px). Nothing goes over the footer rule.
- Every chart has a clear title on both axes, y as well as x, with units, for example "Net load (kW per home)" and "Time of day". Size axis titles to match the chart's own tick labels. If you crop one panel out of a multi-panel figure, the shared axis title is usually lost: put it back beside the panel in Arial (for example, a rotated span next to the image), not only in a caption.
- Classes to use: `card`, `card warm`, `label`, `title`, `emph`, `big`, `pill`, `insight`, `grid2`, `grid3`, `source`, plus the layout classes in [Slide layouts](#slide-layouts).

## Running order and headlines

- **PhD updates:** use the phd-deck running order: Cover, Update, Body (one section per thread), Discussion. The Discussion slides must ask the audience to decide or answer something.
- **Everything else** (design explainers, built reports, docs decks): Cover, Context, Body, Decision, Appendix. The Decision slide asks the reader to decide or check something.
- The template's section names (Openers, Numbers, Process and so on) only group the gallery. Real decks use the running order above.

In both orders, the main slides number 3, 5 or 9, and the appendix holds the detail.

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
8. Count the main slides: 3, 5 or 9 (the `?check` banner does not count them). Leave out the cover and the appendix.
