"""Left-to-right issue tree with a navy root and one orange focal branch."""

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
    "Issue tree decomposing how a distribution network could reduce evening peak "
    "demand (illustrative). The storage branch is the focus of this study."
)
H = 0.62
W_ROOT, W_BRANCH, W_LEAF = 2.9, 2.7, 2.9
X_ROOT, X_BRANCH, X_LEAF = 0.0, 3.6, 7.4


def node(ax, x, y, w, text, face, colour, bold=False):
    """Draw a rounded node of width w centred on (x, y)."""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - H / 2), w, H,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=face, ec="none"))
    ax.text(x, y, text, ha="center", va="center", fontsize=11, color=colour,
            fontweight="bold" if bold else "normal")


def elbow(ax, x0, y0, x1, y1, colour):
    """Draw a right-angle connector from a parent edge x0 to a child edge x1."""
    xm = (x0 + x1) / 2
    ax.plot([x0, xm, xm, x1], [y0, y0, y1, y1], color=colour, lw=1.4)


def main() -> None:
    apply_style()
    p = PALETTE
    tree = {
        ("Shift flexible load", 3.0): ["Smart hot water", "EV charging windows"],
        ("Store energy", 0.0): ["Home batteries", "Community battery"],
        ("Send price signals", -3.0): ["Time-of-use tariffs", "Peak rebates"],
    }
    focal = "Store energy"

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    node(ax, X_ROOT, 0, W_ROOT, "Reduce evening peak", p["navy"], p["white"], bold=True)
    for (branch, y), leaves in tree.items():
        is_focal = branch == focal
        line = p["orange"] if is_focal else p["grey"]
        elbow(ax, X_ROOT + W_ROOT / 2, 0, X_BRANCH - W_BRANCH / 2, y, line)
        node(ax, X_BRANCH, y, W_BRANCH, branch,
             p["orange"] if is_focal else p["panel"], p["navy"], bold=is_focal)
        for k, leaf in enumerate(leaves):
            ly = y + (0.8 if k == 0 else -0.8)
            elbow(ax, X_BRANCH + W_BRANCH / 2, y, X_LEAF - W_LEAF / 2, ly, line)
            node(ax, X_LEAF, ly, W_LEAF, leaf,
                 p["tint"] if is_focal else p["panel"], p["navy"])
    ax.set_xlim(-1.5, 8.9)
    ax.set_ylim(-4.2, 4.2)
    ax.axis("off")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
