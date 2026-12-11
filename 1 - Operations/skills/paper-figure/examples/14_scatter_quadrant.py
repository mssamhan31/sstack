"""Annotated scatter with a tinted focal quadrant, trend line and labelled outliers."""

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from style import PALETTE, apply_style, save_figure_with_caption  # noqa: E402

OUT_DIR = Path(os.environ.get("PAPER_FIGURE_OUT") or Path(__file__).resolve().parent)
CAPTION = (
    "Rooftop solar size against self-consumption for 120 homes (synthetic data). "
    "Self-consumption falls as systems grow; three labelled homes in the shaded "
    "quadrant pair large systems with high self-consumption."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(14)
    outliers = {"Home 17": (10.8, 72), "Home 42": (9.6, 66), "Home 88": (11.5, 61)}
    size = rng.uniform(2, 12, 120 - len(outliers))
    selfc = 78 - 3.6 * size + rng.normal(0, 6, size.size)
    all_size = np.r_[size, [x for x, _ in outliers.values()]]
    all_selfc = np.r_[selfc, [y for _, y in outliers.values()]]
    x_split, y_split = 7, 55

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.add_patch(plt.Rectangle((x_split, y_split), 13 - x_split, 85 - y_split,
                               color=p["tint"], lw=0, zorder=0))
    ax.axvline(x_split, color=p["rule"], lw=1, zorder=0)
    ax.axhline(y_split, color=p["rule"], lw=1, zorder=0)
    ax.scatter(size, selfc, s=22, color=p["slate"], alpha=0.7, lw=0)
    coef = np.polyfit(all_size, all_selfc, 1)
    xs = np.array([2, 12.5])
    ax.plot(xs, np.polyval(coef, xs), color=p["navy"], lw=1.6, ls="--")
    ax.text(12.6, np.polyval(coef, 12.5), f"Trend {coef[0]:.1f} pp/kW", va="center",
            fontsize=10, color=p["navy"])
    for name, (x, y) in outliers.items():
        ax.scatter(x, y, s=60, color=p["orange"], zorder=4)
        ax.text(x - 0.25, y, name, ha="right", va="center", fontsize=10,
                color=p["navy"])
    ax.text(12.9, 83, "Large and well used", ha="right", va="top", fontsize=11,
            fontweight="bold", color=p["navy"])
    ax.set_xlim(1.5, 13)
    ax.set_ylim(20, 85)
    ax.set_xlabel("Rooftop solar size (kW)")
    ax.set_ylabel("Self-consumption (%)")
    ax.grid(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
