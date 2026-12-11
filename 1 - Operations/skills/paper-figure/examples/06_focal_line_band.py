"""Orange focal curve with an uncertainty band over muted grey baselines."""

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
    "Illustrative summer net load for an average household (synthetic data). Battery "
    "control flattens the evening peak; the shaded band shows an illustrative spread "
    "across households."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(6)
    h = np.linspace(0, 24, 97)
    base = 0.45 + 0.35 * np.exp(-((h - 8) / 1.8) ** 2) + 1.1 * np.exp(-((h - 19) / 2.2) ** 2)
    solar = 1.4 * np.clip(np.sin((h - 6) / 13 * np.pi), 0, None)
    no_battery = base
    solar_only = base - solar
    battery = solar_only + 0.75 * np.exp(-((h - 12.5) / 2.6) ** 2) \
        - 0.85 * np.exp(-((h - 19) / 2.0) ** 2)
    battery = battery + rng.normal(0, 0.015, h.size)
    spread = 0.12 + 0.1 * np.exp(-((h - 18) / 3) ** 2)

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(h, no_battery, color=p["grey"], lw=1.6)
    ax.plot(h, solar_only, color=p["slate"], lw=1.6)
    ax.fill_between(h, battery - spread, battery + spread, color=p["orange"], alpha=0.2,
                    lw=0)
    ax.plot(h, battery, color=p["orange"], lw=2.8)
    ax.axhline(0, color=p["grey"], lw=0.8)
    for x, y, label, colour, weight in (
        (12.5, 0.55, "No solar", p["grey"], "normal"),
        (12.5, -1.07, "Solar only", p["slate"], "normal"),
        (21.3, 0.2, "Solar + battery", p["orange"], "bold"),
    ):
        ax.text(x, y, label, ha="center", va="center", fontsize=10.5, color=colour,
                fontweight=weight)
    ax.set_xlim(0, 24)
    ax.set_ylim(-1.2, 1.7)
    ax.set_xticks(range(0, 25, 6), ["00:00", "06:00", "12:00", "18:00", "24:00"])
    ax.set_xlabel("Time of day")
    ax.set_ylabel("Net load (kW)")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
