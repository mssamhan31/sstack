"""Two-by-two trade-off matrix with a tinted sweet-spot quadrant."""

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
    "Peak reduction against cost per household for five demand-response options "
    "(synthetic data). Smart hot water sits in the low-cost, high-impact quadrant."
)


def main() -> None:
    apply_style()
    p = PALETTE
    options = {
        "Smart hot water": (0.8, 0.78),
        "Time-of-use tariff": (0.25, 0.4),
        "Home battery": (3.4, 0.85),
        "Peak rebate": (1.4, 0.28),
        "Community battery": (2.6, 0.62),
    }
    focal = "Smart hot water"
    x_mid, y_mid = 2.0, 0.5

    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    ax.add_patch(plt.Rectangle((0, y_mid), x_mid, 1 - y_mid, color=p["tint"], lw=0,
                               zorder=0))
    ax.axvline(x_mid, color=p["rule"], lw=1.2, zorder=0)
    ax.axhline(y_mid, color=p["rule"], lw=1.2, zorder=0)
    corners = [
        (0.08, 0.97, "Sweet spot", p["navy"], "bold"),
        (3.92, 0.97, "High impact, costly", p["slate"], "normal"),
        (0.08, 0.03, "Cheap, low impact", p["slate"], "normal"),
        (3.92, 0.03, "Avoid", p["slate"], "normal"),
    ]
    for x, y, text, colour, weight in corners:
        ax.text(x, y, text, ha="left" if x < x_mid else "right",
                va="top" if y > y_mid else "bottom", fontsize=11, color=colour,
                fontweight=weight)
    for name, (x, y) in options.items():
        is_focal = name == focal
        ax.scatter(x, y, s=110 if is_focal else 70,
                   color=p["orange"] if is_focal else p["navy"], zorder=3)
        ax.text(x + 0.12, y, name, va="center", fontsize=10.5, color=p["navy"],
                fontweight="bold" if is_focal else "normal")
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Cost per household (AUD thousand)")
    ax.set_ylabel("Peak reduction (kW per home)")
    ax.grid(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
