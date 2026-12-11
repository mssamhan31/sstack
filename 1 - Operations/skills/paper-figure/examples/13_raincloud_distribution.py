"""Raincloud plot: half-violin, quantile bar, jittered points and a focal median."""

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
    "Distribution of annual bill savings for 150 households per tariff (synthetic "
    "data). Clouds show density, bars the interquartile range and dots the medians; "
    "the dynamic tariff has the highest median saving."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(13)
    groups = {
        "Flat": rng.normal(120, 45, 150),
        "Time-of-use": rng.normal(210, 70, 150),
        "Dynamic": rng.gamma(6, 50, 150),
    }
    focal = "Dynamic"

    fig, ax = plt.subplots(figsize=(6.5, 4))
    for i, (name, vals) in enumerate(groups.items()):
        is_focal = name == focal
        colour = p["orange"] if is_focal else p["slate"]
        parts = ax.violinplot(vals, positions=[i], vert=False, widths=0.75,
                              showextrema=False)
        for body in parts["bodies"]:
            verts = body.get_paths()[0].vertices
            verts[:, 1] = np.clip(verts[:, 1], i, None)
            body.set_facecolor(colour)
            body.set_alpha(0.35 if is_focal else 0.25)
            body.set_edgecolor("none")
        jitter = rng.uniform(-0.28, -0.1, vals.size)
        ax.scatter(vals, i + jitter, s=6, color=p["grey"], alpha=0.5, lw=0)
        q1, med, q3 = np.percentile(vals, [25, 50, 75])
        ax.plot([q1, q3], [i, i], color=p["navy"], lw=4, solid_capstyle="butt")
        ax.scatter(med, i, s=70, color=colour, edgecolor=p["white"], lw=1.2, zorder=4)
        ax.text(med, i + 0.48, f"${med:.0f}", ha="center", fontsize=10,
                fontweight="bold" if is_focal else "normal",
                color=p["navy"])
    ax.set_yticks(range(len(groups)), list(groups))
    ax.tick_params(axis="y", length=0, labelsize=11)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(-0.5, 2.75)
    ax.set_xlim(-50, 750)
    ax.set_xlabel("Annual bill saving (AUD)")
    ax.grid(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
