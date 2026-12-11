"""Attribution bridge from a baseline bill to a final bill."""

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
    "Bridge from baseline to final annual electricity bill for a typical household "
    "(synthetic data). Rooftop solar is the largest single saving; a higher network "
    "fee offsets part of the gain."
)


def main() -> None:
    apply_style()
    p = PALETTE
    baseline = 2100
    steps = [("Rooftop\nsolar", -620), ("Home\nbattery", -310),
             ("Tariff\nswitch", -150), ("Network\nfee", 90)]
    final = baseline + sum(v for _, v in steps)

    labels = ["Baseline"] + [s[0] for s in steps] + ["Final"]
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.bar(0, baseline, color=p["grey"], width=0.62)
    ax.text(0, baseline + 40, f"${baseline:,}", ha="center", fontsize=11, color=p["navy"])
    level = baseline
    biggest = min(steps, key=lambda s: s[1])[0]
    for i, (name, delta) in enumerate(steps, start=1):
        bottom = level + min(delta, 0)
        if name == biggest:
            colour = p["orange"]
        else:
            colour = p["navy"] if delta < 0 else p["slate"]
        ax.bar(i, abs(delta), bottom=bottom, color=colour, width=0.62)
        ax.plot([i - 1.31, i - 0.31 + 0.0], [level, level], color=p["grey"], lw=0.8,
                ls=":", zorder=0)
        sign = "+" if delta > 0 else "\u2212"
        ax.text(i, level + max(delta, 0) + 40, f"{sign}${abs(delta)}", ha="center",
                fontsize=11, color=colour, fontweight="bold" if name == biggest else "normal")
        level += delta
    n = len(steps) + 1
    ax.plot([n - 1.31, n - 0.31], [level, level], color=p["grey"], lw=0.8, ls=":", zorder=0)
    ax.bar(n, final, color=p["navy"], width=0.62)
    ax.text(n, final + 40, f"${final:,}", ha="center", fontsize=11, fontweight="bold",
            color=p["navy"])

    ax.set_xticks(range(len(labels)), labels)
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, 2400)
    ax.set_ylabel("Annual bill (AUD)")
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
