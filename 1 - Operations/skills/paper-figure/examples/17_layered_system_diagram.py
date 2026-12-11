"""Three-tier data-to-decision architecture with one orange focal module."""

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
    "Architecture of a home energy management system from data to decisions "
    "(illustrative). The dispatch optimiser, highlighted, is the contribution of "
    "this work."
)
W, H = 2.45, 0.7


def node(ax, x, y, text, face, colour, bold=False):
    """Draw a rounded node centred on (x, y)."""
    ax.add_patch(FancyBboxPatch((x - W / 2, y - H / 2), W, H,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=face, ec="none", zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=11, color=colour,
            fontweight="bold" if bold else "normal", zorder=3)


def main() -> None:
    apply_style()
    p = PALETTE
    tiers = [
        ("Decisions", 3.0, ["Battery schedule", "Customer report"]),
        ("Models", 1.5, ["Load forecast", "Dispatch optimiser", "Solar forecast"]),
        ("Data", 0.0, ["Smart meters", "Weather feed", "Tariff tables"]),
    ]
    focal = "Dispatch optimiser"
    xs3 = [1.9, 4.6, 7.3]
    xs2 = [3.25, 5.95]

    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    for label, y, items in tiers:
        ax.add_patch(FancyBboxPatch((0.5, y - 0.6), 8.1, 1.2,
                                    boxstyle="round,pad=0,rounding_size=0.1",
                                    fc=p["panel"], ec="none", zorder=0))
        ax.text(0.4, y, label, ha="right", va="center", fontsize=12,
                fontweight="bold", color=p["slate"])
        xs = xs3 if len(items) == 3 else xs2
        for x, item in zip(xs, items):
            is_focal = item == focal
            if is_focal:
                face, colour = p["orange"], p["navy"]
            elif label == "Decisions":
                face, colour = p["navy"], p["white"]
            else:
                face, colour = p["white"], p["navy"]
            node(ax, x, y, item, face, colour, bold=is_focal)
    links = [((xs3[1], 0.35), (xs3[1], 1.15)),
             ((xs3[1], 1.85), (xs2[0], 2.65)),
             ((xs3[1], 1.85), (xs2[1], 2.65))]
    for (x0, y0), (x1, y1) in links:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=1,
                    arrowprops=dict(arrowstyle="-|>", color=p["orange"], lw=1.8,
                                    shrinkA=0, shrinkB=0))
    ax.set_xlim(-1.1, 8.75)
    ax.set_ylim(-0.75, 3.75)
    ax.axis("off")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
