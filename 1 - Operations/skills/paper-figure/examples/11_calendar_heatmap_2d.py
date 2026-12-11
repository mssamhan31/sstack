"""365-day by 24-hour heatmap with a horizontal colour bar and season ticks."""

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from style import PALETTE, apply_style, save_figure_with_caption  # noqa: E402

OUT_DIR = Path(os.environ.get("PAPER_FIGURE_OUT") or Path(__file__).resolve().parent)
CAPTION = (
    "Hourly household load across one year (synthetic data, southern hemisphere). "
    "Evening demand is highest in winter, with a second band on hot summer afternoons."
)


def main() -> None:
    apply_style()
    p = PALETTE
    rng = np.random.default_rng(11)
    day = np.arange(365)[None, :]
    hour = np.arange(24)[:, None]
    winter = np.cos((day - 180) / 365 * 2 * np.pi) * 0.5 + 0.5
    summer = 1 - winter
    load = (
        0.3
        + 0.3 * np.exp(-((hour - 7.5) / 1.5) ** 2) * (0.6 + winter)
        + 1.2 * np.exp(-((hour - 19) / 2.2) ** 2) * (0.5 + winter)
        + 0.8 * np.exp(-((hour - 15) / 2.5) ** 2) * summer ** 3
    )
    load = load + rng.normal(0, 0.015, load.shape)

    cmap = LinearSegmentedColormap.from_list("deck", [p["white"], p["slate"], p["navy"]])
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    im = ax.imshow(load, aspect="auto", origin="lower", cmap=cmap,
                   extent=(0, 365, 0, 24), interpolation="nearest")
    ax.grid(False)
    ax.set_yticks([0, 6, 12, 18, 24], ["00:00", "06:00", "12:00", "18:00", "24:00"])
    ax.set_ylabel("Hour of day")
    ax.set_xticks([29.5, 105, 197, 288.5], ["Summer", "Autumn", "Winter", "Spring"])
    ax.tick_params(axis="x", length=0)
    for edge in (59, 151, 243, 334):
        ax.axvline(edge, color=p["white"], lw=1.2)
    cbar = fig.colorbar(im, ax=ax, orientation="horizontal", fraction=0.06, pad=0.14,
                        aspect=40)
    cbar.set_label("Household load (kW)")
    cbar.outline.set_visible(False)
    save_figure_with_caption(fig, OUT_DIR / f"{Path(__file__).stem}.png", CAPTION, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
