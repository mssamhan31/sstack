"""Compact annotated correlation matrix with high-contrast cell values."""

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from style import PALETTE, apply_style, save_figure_with_caption  # noqa: E402

OUT_DIR = Path(os.environ.get("PAPER_FIGURE_OUT") or Path(__file__).resolve().parent)
CAPTION = (
    "Pearson correlation between half-hourly household variables (synthetic data). "
    "Battery state of charge tracks solar output most closely (r = 0.90)."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(12)
    n = 2000
    solar = rng.gamma(2, 1, n)
    temp = 0.6 * solar + rng.normal(0, 1, n)
    load = 0.5 * temp - 0.3 * solar + rng.normal(0, 1, n)
    price = 0.7 * load - 0.4 * solar + rng.normal(0, 1, n)
    soc = 0.9 * solar + rng.normal(0, 0.65, n)
    names = ["Solar", "Temperature", "Load", "Price", "Battery SoC"]
    corr = np.corrcoef([solar, temp, load, price, soc])
    sub = corr[1:, :-1].copy()
    rows, cols = names[1:], names[:-1]
    mask = np.triu(np.ones_like(sub, dtype=bool), k=1)
    sub[mask] = np.nan

    cmap = LinearSegmentedColormap.from_list("div", [p["grey"], p["white"], p["navy"]])
    cmap.set_bad(p["white"])
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    ax.imshow(sub, cmap=cmap, vmin=-1, vmax=1)
    for i in range(len(rows)):
        for j in range(i + 1):
            v = sub[i, j]
            colour = p["white"] if abs(v) > 0.5 else p["navy"]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=11,
                    color=colour, fontweight="bold" if (i, j) == (3, 0) else "normal")
    ax.add_patch(plt.Rectangle((-0.47, 2.53), 0.94, 0.94, fill=False, ec=p["orange"],
                               lw=3, clip_on=False))
    ax.set_xticks(range(len(cols)), cols, rotation=30, ha="right")
    ax.set_yticks(range(len(rows)), rows)
    ax.tick_params(length=0)
    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
