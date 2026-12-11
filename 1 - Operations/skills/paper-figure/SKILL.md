---
name: paper-figure
description: Make publication-grade matplotlib figures for journal papers, theses and reports in the same navy, orange and grey palette as html-deck, with one clear message per figure and a companion caption file. Use when asked for a paper figure, journal figure, publication figure, a matplotlib chart for a paper, a figure for a thesis, a methodology or architecture diagram for a paper, or to restyle an existing chart for publication. Not for slides; use html-deck for those.
---

# Paper figure

One figure, one to three messages, read in five seconds. Calibrated to the editorial craft of top energy journals and consulting exhibits.

## Non-negotiable

1. **Always use [scripts/style.py](./scripts/style.py).** Call `apply_style()` before plotting and save with `save_figure_with_caption()`. Never hand-roll rcParams.
2. **Caption goes in a `.txt` file, never in the image.** `save_figure_with_caption(fig, out_path, caption)` writes `<stem>.png` and `<stem>_caption.txt` (UTF-8). A blank caption raises `ValueError`. No in-image figure titles that restate the caption.
3. **Start from the closest example** in [examples/](./examples/). Copy it, then change the data and words.

## Palette

The same tokens as [html-deck](../html-deck/SKILL.md), via `PALETTE`:

| Token | Hex | Use |
|---|---|---|
| navy | `#223041` | Primary data, structure, titles |
| orange | `#F39A24` | The focal element only (1–2 per figure) |
| slate | `#566272` | Secondary series, axis labels |
| grey | `#7C858F` | Muted baselines, ticks, notes |
| rule | `#E3E1E1` | Gridlines, borders |
| panel | `#F4F5F6` | Neutral shading |
| tint | `#F6E5D0` | Warm highlight band or quadrant |
| white | `#FFFFFF` | Background |

## Typography

Arial, falling back to DejaVu Sans or Helvetica. Minimum sizes at print scale: ticks 10 pt, axis labels 11 pt, panel titles 13 pt, direct annotations 10 pt. Save at 300 dpi (the helper default). The bundled examples pass `dpi=200` only to keep the repository small.

## Editorial rules

1. **Hierarchy.** One focal element in orange (or navy); everything else slate or grey.
2. **One to three messages.** Say them with direct labels and short callouts, not a legend.
3. **Clean axes.** Top and right spines off; subtle horizontal grid or none when direct-labelled. Units on every axis.
4. **Breathing room.** Modest size (about 6.5 × 4 in), nothing clipped or overlapping.
5. **Diagrams.** Flat rounded boxes, at most four to six words per node, arrows only where flow matters.

## Hard anti-patterns (never produce)

- Walls of four or more tiny panels.
- Tiny or unreadable fonts.
- The default matplotlib or seaborn look: blue-orange cycle, boxed legends, heavy grids, cramped margins.
- Rainbow or jet colour maps; more than one orange element competing for attention.
- Wordy text boxes in methodology diagrams.
- A caption, source note or long title baked into the image.

## Examples

Pick by the message, then copy the closest script.

| Message | Examples |
|---|---|
| Compare or rank | `01_paired_cagr_bars`, `02_horizontal_ranked_bars`, `03_lollipop_gap`, `04_waterfall_bridge`, `05_slope_comparison` |
| Change over time or a daily profile | `06_focal_line_band`, `07_annotated_event_series`, `08_dual_panel_aligned`, `09_stacked_area_share`, `10_step_dispatch_profile` |
| Distribution, relationship or matrix | `11_calendar_heatmap_2d`, `12_annotated_matrix`, `13_raincloud_distribution`, `14_scatter_quadrant` |
| Concept, method or architecture | `15_horizontal_issue_tree`, `16_two_branch_pipeline`, `17_layered_system_diagram`, `18_decision_matrix_2x2` |

Each script is standalone, uses deterministic synthetic data, and writes its `.png` and `_caption.txt` beside itself (or into `PAPER_FIGURE_OUT` if set). Look at the PNG before copying.

## Requirements

Python 3.10+, `matplotlib`, `numpy` and `Pillow`. Tests need `pytest`.

## Build and check

```powershell
python "1 - Operations/skills/paper-figure/examples/build_all.py"
python -m pytest "1 - Operations/skills/paper-figure/scripts/test_style.py" -q
```

`build_all.py` renders all 18 examples into a temporary folder, checks every PNG decodes and every caption is non-blank UTF-8, and only then replaces the files in `examples/`.

## Before you hand over a figure

- [ ] One focal element; the message is readable in five seconds.
- [ ] No legend where a direct label would do; units on axes.
- [ ] Nothing clipped, overlapping or below 10 pt.
- [ ] `<stem>_caption.txt` exists, states the message, and says if data are synthetic or illustrative.
