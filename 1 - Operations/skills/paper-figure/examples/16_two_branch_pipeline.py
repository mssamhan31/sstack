"""Flat two-branch workflow comparing a baseline and a proposed method."""

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from style import PALETTE, apply_style, save_figure_with_caption  # noqa: E402

OUT_DIR = Path(os.environ.get("PAPER_FIGURE_OUT") or Path(__file__).resolve().parent)
CAPTION = (
    "Workflow comparing the baseline and proposed battery scheduling methods "
    "(illustrative). Both branches share inputs and evaluation; only the forecast "
    "and dispatch steps differ."
)
W, H = 1.9, 0.8


def node(ax, x, y, text, face, colour, bold=False):
    """Draw a rounded node centred on (x, y)."""
    ax.add_patch(FancyBboxPatch((x - W / 2, y - H / 2), W, H,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=face, ec="none"))
    ax.text(x, y, text, ha="center", va="center", fontsize=10.5, color=colour,
            fontweight="bold" if bold else "normal", linespacing=1.2)


def arrow(ax, x0, y0, x1, y1, colour):
    """Draw a straight arrow between two points."""
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=1.4,
                                shrinkA=0, shrinkB=0))


def main() -> None:
    apply_style()
    p = PALETTE
    xs = [0, 2.5, 5.0, 7.5]
    top, bot = 1.0, -1.0

    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    node(ax, xs[0], 0, "Smart meter\ndata", p["navy"], p["white"], bold=True)
    node(ax, xs[1], top, "Seasonal\nprofile", p["panel"], p["navy"])
    node(ax, xs[2], top, "Rule-based\ndispatch", p["panel"], p["navy"])
    node(ax, xs[1], bot, "Learned load\nforecast", p["tint"], p["navy"])
    node(ax, xs[2], bot, "Optimised\ndispatch", p["orange"], p["navy"], bold=True)
    node(ax, xs[3], 0, "Compare bills\nand peaks", p["navy"], p["white"], bold=True)

    for y, colour in ((top, p["grey"]), (bot, p["orange"])):
        arrow(ax, xs[0] + W / 2, 0, xs[1] - W / 2, y, colour)
        arrow(ax, xs[1] + W / 2, y, xs[2] - W / 2, y, colour)
        arrow(ax, xs[2] + W / 2, y, xs[3] - W / 2, 0, colour)
    ax.text(xs[1] - W / 2, top + 0.62, "Baseline", fontsize=11, color=p["slate"],
            fontweight="bold")
    ax.text(xs[1] - W / 2, bot - 0.62, "Proposed", fontsize=11, color=p["orange"],
            fontweight="bold", va="top")
    ax.set_xlim(-1.1, 8.6)
    ax.set_ylim(-1.9, 1.9)
    ax.axis("off")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
