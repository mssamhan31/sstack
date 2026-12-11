"""Sorted horizontal bars with one orange focal bar and direct value labels."""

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
    "Mean annual bill saving by tariff option for a household with solar and a battery "
    "(synthetic data). The time-of-use tariff delivers the largest saving."
)


def main() -> None:
    apply_style()
    p = PALETTE
    savings = {
        "Time-of-use": 412,
        "Wholesale-linked": 356,
        "Demand charge": 298,
        "Solar sponge": 251,
        "Two-rate": 187,
        "Flat rate": 120,
    }
    items = sorted(savings.items(), key=lambda kv: kv[1])
    labels = [k for k, _ in items]
    values = [v for _, v in items]
    colours = [p["orange"] if k == "Time-of-use" else p["slate"] for k in labels]

    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    bars = ax.barh(labels, values, color=colours, height=0.62)
    for bar, v, k in zip(bars, values, labels):
        ax.text(v + 8, bar.get_y() + bar.get_height() / 2, f"${v}",
                va="center", fontsize=11,
                fontweight="bold" if k == "Time-of-use" else "normal",
                color=p["navy"])
    ax.set_xlim(0, 470)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.grid(False)
    ax.tick_params(axis="y", length=0, labelsize=11)
    ax.set_title("Annual bill saving (AUD per household)")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
