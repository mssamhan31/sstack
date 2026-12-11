"""Stacked area composition over time with inline band labels."""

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
    "Share of annual generation by source in a stylised grid, 2010 to 2030 (synthetic "
    "data). Solar grows from 2% to 38% of supply."
)


def main() -> None:
    apply_style()
    p = PALETTE
    years = np.arange(2010, 2031)
    x = (years - 2010) / 20
    solar = 2 + 36 * x ** 1.4
    wind = 5 + 22 * x
    gas = 18 - 4 * x
    coal = 100 - solar - wind - gas

    fig, ax = plt.subplots(figsize=(6.5, 4))
    bands = [("Coal", coal, p["grey"]), ("Gas", gas, "#A9B0B8"),
             ("Wind", wind, p["slate"]), ("Solar", solar, p["orange"])]
    ax.stackplot(years, *[b[1] for b in bands], colors=[b[2] for b in bands],
                 edgecolor=p["white"], linewidth=0.8)
    bottom = np.zeros_like(x)
    label_year = 2026
    i = int(label_year - 2010)
    for name, vals, colour in bands:
        mid = bottom[i] + vals[i] / 2
        text_colour = p["navy"] if name in ("Gas", "Solar") else p["white"]
        ax.text(label_year, mid, name, ha="center", va="center",
                fontsize=11, fontweight="bold", color=text_colour)
        end_mid = bottom[-1] + vals[-1] / 2
        ax.text(2030.4, end_mid, f"{vals[-1]:.0f}%", va="center", fontsize=10.5,
                color=p["navy"], fontweight="bold" if name == "Solar" else "normal")
        bottom = bottom + vals
    ax.set_xlim(2010, 2030)
    ax.set_ylim(0, 100)
    ax.set_xticks(range(2010, 2031, 5))
    ax.set_ylabel("Share of generation (%)")
    ax.grid(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
