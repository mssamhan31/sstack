"""Paired bars per segment with a CAGR arrow and split panel shading."""

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from style import PALETTE, apply_style, save_figure_with_caption  # noqa: E402

OUT_DIR = Path(os.environ.get("PAPER_FIGURE_OUT") or Path(__file__).resolve().parent)
CAPTION = (
    "Installed battery capacity by segment, 2020 and 2030 (synthetic data). "
    "Commercial capacity grows fastest, at a 24% compound annual growth rate."
)


def main() -> None:
    apply_style()
    p = PALETTE
    segments = ["Residential", "Commercial"]
    start = [1.8, 0.6]
    end = [6.2, 5.2]
    years = 10

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.axvspan(-0.6, 1.5, color=p["panel"], zorder=0)
    ax.axvspan(1.5, 3.6, color=p["tint"], zorder=0)
    width = 0.7
    for i, (seg, a, b) in enumerate(zip(segments, start, end)):
        x0, x1 = i * 2.1, i * 2.1 + 0.9
        focal = seg == "Commercial"
        ax.bar(x0, a, width, color=p["grey"])
        ax.bar(x1, b, width, color=p["navy"])
        for x, v in ((x0, a), (x1, b)):
            ax.text(x, v + 0.15, f"{v:.1f}", ha="center", va="bottom", fontsize=11,
                    color=p["navy"])
        cagr = (b / a) ** (1 / years) - 1
        colour = p["orange"] if focal else p["slate"]
        ax.annotate("", xy=(x1 - width / 2 - 0.05, b - 0.2), xytext=(x0, a + 0.75),
                    arrowprops=dict(arrowstyle="-|>", color=colour, lw=2,
                                    shrinkA=0, shrinkB=0))
        ax.text(x0 - 0.05, (a + b) / 2 + 1.0, f"+{cagr:.0%} a year",
                ha="center", fontsize=11, fontweight="bold", color=colour)
        ax.text((x0 + x1) / 2, 7.9, seg, ha="center", fontsize=12,
                fontweight="bold", color=p["navy"])

    ax.set_xticks([0, 0.9, 2.1, 3.0], ["2020", "2030", "2020", "2030"])
    ax.set_xlim(-0.6, 3.6)
    ax.set_ylim(0, 8.4)
    ax.set_ylabel("Installed capacity (GWh)")
    ax.grid(False)
    ax.tick_params(axis="x", length=0)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
