"""Shared matplotlib theme for publication figures in the html-deck palette.

Use ``apply_style()`` once before plotting, then ``save_figure_with_caption()``
to write the image and its companion ``<stem>_caption.txt`` file.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
from cycler import cycler

PALETTE: dict[str, str] = {
    "navy": "#223041",
    "orange": "#F39A24",
    "slate": "#566272",
    "grey": "#7C858F",
    "rule": "#E3E1E1",
    "panel": "#F4F5F6",
    "tint": "#F6E5D0",
    "white": "#FFFFFF",
}

FONT_STACK = ["Arial", "DejaVu Sans", "Helvetica"]


def apply_style() -> None:
    """Configure ``matplotlib.rcParams`` for clean, legible paper figures.

    Sets an Arial-first sans-serif font, 300 dpi output, despined top and right
    axes, readable font sizes, a subtle y-only grid in the rule colour and a
    colour cycle led by navy, with orange last so it is used deliberately.
    """
    p = PALETTE
    fallbacks = [f for f in mpl.rcParams["font.sans-serif"] if f not in FONT_STACK]
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": FONT_STACK + fallbacks,
            "font.size": 11,
            "figure.dpi": 300,
            "savefig.dpi": 300,
            "figure.facecolor": p["white"],
            "axes.facecolor": p["white"],
            "savefig.facecolor": p["white"],
            "axes.edgecolor": p["grey"],
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.labelcolor": p["slate"],
            "axes.labelsize": 11,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.titlecolor": p["navy"],
            "axes.titlelocation": "left",
            "axes.titlepad": 10,
            "figure.titlesize": 14,
            "axes.grid": True,
            "axes.grid.axis": "y",
            "axes.axisbelow": True,
            "grid.color": p["rule"],
            "grid.linewidth": 0.8,
            "axes.prop_cycle": cycler(
                color=[p["navy"], p["slate"], p["grey"], p["orange"]]
            ),
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "xtick.color": p["grey"],
            "ytick.color": p["grey"],
            "xtick.labelcolor": p["slate"],
            "ytick.labelcolor": p["slate"],
            "legend.frameon": False,
            "legend.fontsize": 10,
            "lines.linewidth": 2.0,
            "text.color": p["navy"],
        }
    )


def save_figure_with_caption(
    fig,
    out_path,
    caption: str,
    formats: tuple[str, ...] = ("png",),
    dpi: int = 300,
) -> tuple[list[Path], Path]:
    """Save ``fig`` and write its caption to ``<stem>_caption.txt`` beside it.

    The caption is validated before anything is written; a blank caption raises
    ``ValueError``. Parent folders are created as needed. Each format is saved
    with the stem of ``out_path`` and that format's suffix, at ``dpi`` (default
    300) with a tight bounding box. Returns the list of saved image paths and
    the caption path.
    """
    if caption is None or not str(caption).strip():
        raise ValueError("caption must be a non-empty string")
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    stem = out_path.stem

    images: list[Path] = []
    for fmt in formats:
        fmt = fmt.lstrip(".").lower()
        target = out_path.with_name(f"{stem}.{fmt}")
        fig.savefig(target, dpi=dpi, bbox_inches="tight", format=fmt)
        images.append(target)

    caption_path = out_path.with_name(f"{stem}_caption.txt")
    caption_path.write_text(str(caption).strip() + "\n", encoding="utf-8")
    return images, caption_path
