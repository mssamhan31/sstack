"""Two-row shared-x figure: load on top, price below."""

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
    "Feeder load (top) and wholesale price (bottom) at half-hourly resolution over "
    "one day (synthetic data). The price spike coincides with the evening load peak."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(8)
    t = np.arange(48) / 2
    load = 2.2 + 0.8 * np.exp(-((t - 8) / 1.5) ** 2) + 2.0 * np.exp(-((t - 18.5) / 2) ** 2)
    load += rng.normal(0, 0.05, t.size)
    price = 70 - 40 * np.exp(-((t - 12.5) / 2.5) ** 2) + 180 * np.exp(-((t - 18.5) / 1) ** 2)
    price += rng.normal(0, 4, t.size)
    peak = int(np.argmax(price))

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(6.5, 4.6), sharex=True,
                                      gridspec_kw={"height_ratios": [1, 1], "hspace": 0.25})
    for ax in (top, bottom):
        ax.axvspan(17, 20, color=p["tint"], lw=0, zorder=0)
    top.plot(t, load, color=p["navy"])
    top.set_ylabel("Load (MW)")
    top.set_ylim(0, 5)
    top.text(18.5, 4.55, "Evening peak", ha="center", fontsize=10, color=p["slate"])

    bottom.step(t, price, where="mid", color=p["slate"], lw=1.6)
    bottom.scatter(t[peak], price[peak], s=40, color=p["orange"], zorder=3)
    bottom.text(t[peak] + 0.6, price[peak], f"${price[peak]:.0f}/MWh", va="center",
                fontsize=10, fontweight="bold", color=p["navy"])
    bottom.set_ylabel("Price (AUD/MWh)")
    bottom.set_ylim(0, 300)
    bottom.set_xlim(0, 23.5)
    bottom.set_xticks(range(0, 25, 6), ["00:00", "06:00", "12:00", "18:00", "24:00"])
    bottom.set_xlabel("Time of day")
    fig.align_ylabels((top, bottom))
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
