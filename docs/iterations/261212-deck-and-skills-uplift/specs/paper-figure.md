# Spec: Paper-figure skill

## Location
- `1 - Operations/skills/paper-figure/SKILL.md`
- `1 - Operations/skills/paper-figure/scripts/style.py`
- `1 - Operations/skills/paper-figure/scripts/test_style.py`
- `1 - Operations/skills/paper-figure/examples/` (`01_`–`18_` `.py`, `.png`, `_caption.txt`, plus `build_all.py`)

## Palette and typography
Reuse the exact `html-deck` tokens so papers and decks share one visual language:
- Navy `#223041` (primary structure, primary data, titles)
- Orange `#F39A24` (focal highlight, key callout — max 1–2 elements per figure)
- Slate `#566272` (secondary series, axis labels)
- Grey `#7C858F` (muted baselines, ticks, annotations)
- Rule `#E3E1E1` (subtle gridlines/borders)
- Panel `#F4F5F6` (light neutral shading/band)
- Tint `#F6E5D0` (warm highlight shading/band)
- White `#FFFFFF` (figure background)

Typography: Arial (fallback DejaVu Sans / Helvetica). Minimum readable sizes at publication scale (≥10 pt ticks, ≥11 pt axis labels, ≥13 pt panel/figure title, ≥10 pt direct annotations).

## Editorial standards (taste rules)
Calibrated to top-journal + consulting editorial craft (Nature Energy, Economist, McKinsey):
1. **Strong visual hierarchy:** one focal element in orange or navy; supporting series muted in slate/grey.
2. **1–3 key messages per figure:** direct data labels and short callout annotations instead of legend hunting.
3. **Clean axes:** despined top/right, subtle horizontal-only gridlines (or none when direct-labelled), units on both axes.
4. **Hard anti-patterns (never produce):**
   - Cluttered 4+ panel walls of tiny plots.
   - Tiny unreadable fonts.
   - Default matplotlib/seaborn "AI look" (default blue/orange cycle, boxed legends, heavy grids, cramped margins).
   - Wordy text boxes in methodology diagrams (max 4–6 words per node).

## Shared helper (`scripts/style.py`)
- `PALETTE` dict with the 8 hex tokens above.
- `apply_style()`: configures `matplotlib.rcParams` (Arial/sans-serif, crisp DPI 300, despined top/right, legible font sizes, clean tick/grid styling).
- `save_figure_with_caption(fig, out_path, caption, formats=("png",))`:
  - Saves the figure to `out_path` (creating parent dirs if needed, `dpi=300`, `bbox_inches="tight"`).
  - Always writes a companion UTF-8 text file `<stem>_caption.txt` in the same folder containing the stripped caption + trailing newline.
  - Raises `ValueError` if `caption` is empty or whitespace-only.
  - Returns `(list_of_saved_image_paths, caption_path)`.

## The 18 synthetic examples (`examples/`)
Every script runs standalone with synthetic deterministic data (fixed seed), calls `apply_style()` and `save_figure_with_caption()`, and writes its `.png` + `_caption.txt` into `examples/`:

**Comparison & ranking (5)**
1. `01_paired_cagr_bars` — Side-by-side direct-labelled bars with CAGR/delta arrow and split panel shading.
2. `02_horizontal_ranked_bars` — Sorted horizontal bars, orange focal bar, direct value labels, no x-axis ticks.
3. `03_lollipop_gap` — Dumbbell / paired-dot gap chart (baseline vs proposed) with delta labels.
4. `04_waterfall_bridge` — Attribution bridge from baseline to final value with positive/negative step shading.
5. `05_slope_comparison` — Clean 2-period slopegraph with direct end-labels and orange focal trajectory.

**Time series & profiles (5)**
6. `06_focal_line_band` — Orange focal curve + shaded uncertainty band over muted grey baselines, direct end-labels.
7. `07_annotated_event_series` — Time series with tinted event window and 2–3 crisp callouts.
8. `08_dual_panel_aligned` — Clean 2-row shared-x figure (load top, residual/price bottom).
9. `09_stacked_area_share` — 3–4 band composition over time with inline band labels.
10. `10_step_dispatch_profile` — Sub-hourly operational step/bar profile with peak window highlight.

**Distributions, relationships & matrices (4)**
11. `11_calendar_heatmap_2d` — 365-day × 24-hour density heatmap with horizontal colourbar and season ticks.
12. `12_annotated_matrix` — Compact annotated correlation/confusion heatmap with high-contrast cell values.
13. `13_raincloud_distribution` — Half-violin + quantile bar + focal median marker, large legible labels.
14. `14_scatter_quadrant` — Annotated scatter with tinted focal quadrant, trend line, and 2–3 labelled outliers.

**Conceptual & architecture diagrams (4)**
15. `15_horizontal_issue_tree` — Left-to-right decomposition tree (navy root, orange focal branch, concise nodes).
16. `16_two_branch_pipeline` — Flat 2-branch workflow comparing baseline vs proposed method (≤6 words/node).
17. `17_layered_system_diagram` — 3-tier data-to-decision architecture with orange focal module.
18. `18_decision_matrix_2x2` — 2×2 trade-off matrix with tinted sweet-spot quadrant and labelled markers.

`examples/build_all.py` builds into a clean temporary staging directory first, runs all 18 scripts (failing on any non-zero exit), validates that all 18 PNGs decode via `PIL` and all 18 `_caption.txt` files are non-blank UTF-8, and only then replaces outputs in `examples/`. Scripts resolve `scripts/style.py` relative to `Path(__file__).resolve().parents[1] / "scripts"` so each script runs standalone from any working directory. Document Python/matplotlib/PIL/numpy requirements in `SKILL.md`.
