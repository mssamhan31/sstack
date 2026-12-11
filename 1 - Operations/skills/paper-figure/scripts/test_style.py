"""Contract tests for the shared paper-figure style and caption helper."""

import sys
from pathlib import Path

import matplotlib
import pytest
from matplotlib.figure import Figure
from PIL import Image

matplotlib.use("Agg")
sys.path.insert(0, str(Path(__file__).parent))


def test_saves_png_and_utf8_caption_in_new_directory(tmp_path):
    """DoD 2: save a decodable figure and its companion caption, and return both paths."""
    import style

    fig = Figure(figsize=(2, 1))
    fig.subplots().plot([0, 1], [1, 0])
    out_path = tmp_path / "nested" / "figures" / "net_load.png"
    caption_path = out_path.with_name("net_load_caption.txt")

    result = style.save_figure_with_caption(fig, out_path, " \tNet load – 2024 (kW) \n", formats=("png",))

    with Image.open(out_path) as image:
        assert image.format == "PNG"
        image.load()
    assert caption_path.read_text(encoding="utf-8") == "Net load – 2024 (kW)\n"
    assert isinstance(result, tuple)
    images, caption = result
    assert isinstance(images, list)
    assert [Path(image) for image in images] == [out_path]
    assert Path(caption) == caption_path


@pytest.mark.parametrize("caption", ["", " \t\n"], ids=["empty", "whitespace-only"])
def test_rejects_blank_caption_without_writing(tmp_path, caption):
    """DoD 2: reject a blank caption before creating any output."""
    import style

    with pytest.raises(ValueError):
        style.save_figure_with_caption(Figure(), tmp_path / "figures" / "net_load.png", caption)

    assert not list(tmp_path.iterdir())


def test_apply_style_sets_paper_figure_rcparams():
    """DoD 2: use despined axes, 300 dpi, Arial typography and a navy-first colour cycle."""
    import style

    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        style.apply_style()

        rc = matplotlib.rcParams
        assert rc["axes.spines.top"] is False
        assert rc["axes.spines.right"] is False
        assert rc["savefig.dpi"] == rc["figure.dpi"] == 300
        family = rc["font.family"][0]
        assert (rc["font.sans-serif"][0] if family == "sans-serif" else family) == "Arial"
        first_colour = rc["axes.prop_cycle"].by_key()["color"][0]
        assert first_colour.lower() == style.PALETTE["navy"].lower() == "#223041"
