"""Time series with a tinted event window and a few crisp callouts."""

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
    "Daily mean wholesale electricity price over one summer (synthetic data). "
    "A five-day heatwave lifts prices nearly fourfold before they return to trend."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(7)
    days = np.arange(120)
    price = 80 + 10 * np.sin(days / 120 * 2 * np.pi) + rng.normal(0, 6, days.size)
    event = (days >= 58) & (days <= 62)
    price[event] += np.array([90, 190, 240, 160, 60])
    peak_day = int(days[np.argmax(price)])

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.axvspan(57.5, 62.5, color=p["tint"], lw=0, zorder=0)
    ax.plot(days, price, color=p["navy"], lw=1.6)
    ax.plot(days[event], price[event], color=p["orange"], lw=2.6)
    ax.scatter(peak_day, price[peak_day], s=45, color=p["orange"], zorder=4)
    ax.annotate(f"Peak ${price[peak_day]:.0f}/MWh", xy=(peak_day, price[peak_day]),
                xytext=(peak_day + 10, price[peak_day] - 5), fontsize=11,
                fontweight="bold", color=p["navy"],
                arrowprops=dict(arrowstyle="-", color=p["grey"], lw=0.8))
    ax.text(60, 345, "Heatwave", ha="center", fontsize=10, color=p["slate"])
    ax.annotate("Typical day ~$80/MWh", xy=(20, 85), xytext=(8, 190), fontsize=10,
                color=p["slate"], arrowprops=dict(arrowstyle="-", color=p["grey"], lw=0.8))
    ax.set_xlim(0, 119)
    ax.set_ylim(0, 370)
    ax.set_xlabel("Day of summer")
    ax.set_ylabel("Wholesale price (AUD/MWh)")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
