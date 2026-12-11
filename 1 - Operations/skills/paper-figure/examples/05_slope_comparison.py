"""Two-period slopegraph with direct end labels and one orange focal line."""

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
    "Share of detached homes with rooftop solar by region, 2015 and 2025 (synthetic "
    "data). Region C moves from fourth to first place."
)


def main() -> None:
    apply_style()
    p = PALETTE
    regions = {
        "Region A": (24, 38),
        "Region B": (21, 33),
        "Region C": (16, 44),
        "Region D": (18, 27),
        "Region E": (11, 20),
    }
    focal = "Region C"

    fig, ax = plt.subplots(figsize=(5.5, 4.2))
    for name, (a, b) in regions.items():
        is_focal = name == focal
        colour = p["orange"] if is_focal else p["grey"]
        ax.plot([0, 1], [a, b], color=colour, lw=2.8 if is_focal else 1.6,
                marker="o", ms=6, zorder=3 if is_focal else 2)
        weight = "bold" if is_focal else "normal"
        ax.text(-0.04, a, f"{name}  {a}%", ha="right", va="center", fontsize=10,
                color=p["navy"] if is_focal else p["slate"], fontweight=weight)
        ax.text(1.04, b, f"{b}%  {name}", ha="left", va="center", fontsize=10,
                color=p["navy"] if is_focal else p["slate"], fontweight=weight)

    ax.set_xlim(-0.55, 1.55)
    ax.set_ylim(8, 47)
    ax.set_xticks([0, 1], ["2015", "2025"], fontsize=12, fontweight="bold")
    ax.tick_params(axis="x", length=0, colors=p["navy"])
    ax.set_yticks([])
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.grid(False)
    ax.set_title("Homes with rooftop solar (%)")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
