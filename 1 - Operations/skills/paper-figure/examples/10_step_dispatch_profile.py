"""Sub-hourly battery dispatch step profile with a highlighted peak window."""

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
    "Home battery power at 15-minute resolution over one day (synthetic data). The "
    "battery charges from midday solar and discharges through the 4 pm to 9 pm peak."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(10)
    t = np.arange(96) / 4
    power = np.zeros_like(t)
    charge = (t >= 9.5) & (t < 14.5)
    peak = (t >= 16) & (t < 21)
    power[charge] = -3.2 + rng.normal(0, 0.25, charge.sum())
    power[peak] = 2.6 + rng.normal(0, 0.35, peak.sum())
    power = np.round(power, 2)

    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.axvspan(16, 21, color=p["tint"], lw=0, zorder=0)
    colours = np.where(peak, p["orange"], np.where(charge, p["slate"], p["grey"]))
    ax.bar(t, power, width=0.25, align="edge", color=colours, lw=0)
    ax.axhline(0, color=p["grey"], lw=0.8)
    ax.text(18.5, 3.9, "Peak window", ha="center", fontsize=10, color=p["slate"])
    ax.text(12, -4.2, "Charging from solar", ha="center", fontsize=10, color=p["slate"])
    ax.text(18.5, 3.35, "Discharge", ha="center", fontsize=10, fontweight="bold",
            color=p["navy"])
    ax.set_xlim(0, 24)
    ax.set_ylim(-4.6, 4.4)
    ax.set_xticks(range(0, 25, 6), ["00:00", "06:00", "12:00", "18:00", "24:00"])
    ax.set_xlabel("Time of day")
    ax.set_ylabel("Battery power (kW)")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
