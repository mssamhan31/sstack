"""Dumbbell gap chart comparing baseline and proposed values with delta labels."""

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
    "Solar self-consumption by household type under baseline and proposed battery "
    "control (synthetic data). Working families gain the most, at 21 percentage points."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rows = [
        ("Retired couple", 52, 63),
        ("Single adult", 38, 51),
        ("Shared house", 44, 58),
        ("Home office", 47, 62),
        ("Working family", 31, 52),
    ]
    focal = "Working family"

    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for i, (name, base, prop) in enumerate(rows):
        colour = p["orange"] if name == focal else p["navy"]
        ax.plot([base, prop], [i, i], color=p["rule"], lw=4, solid_capstyle="round",
                zorder=1)
        ax.scatter(base, i, s=70, color=p["grey"], zorder=2)
        ax.scatter(prop, i, s=90, color=colour, zorder=3)
        ax.text(prop + 1.6, i, f"+{prop - base} pp", va="center", fontsize=11,
                color=colour, fontweight="bold" if name == focal else "normal")
    ax.text(rows[-1][1], len(rows) - 0.45, "Baseline", ha="center", fontsize=10,
            color=p["grey"])
    ax.text(rows[-1][2], len(rows) - 0.45, "Proposed", ha="center", fontsize=10,
            color=p["orange"])
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_ylim(-0.6, len(rows) - 0.2)
    ax.set_xlim(25, 75)
    ax.set_xlabel("Solar self-consumption (%)")
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=11)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
