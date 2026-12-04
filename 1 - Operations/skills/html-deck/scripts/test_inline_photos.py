"""Tests for inline_photos.py: a finished deck must carry its photos inside the file, never as links."""
import base64
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image

SCRIPT = Path(__file__).with_name("inline_photos.py")


def run(deck, *args):
    return subprocess.run([sys.executable, str(SCRIPT), str(deck), *args], capture_output=True, text=True)


def make_photo(path, width=2400, height=1200):
    Image.new("RGB", (width, height), (34, 48, 65)).save(path)


def embedded_width(html):
    data = html.split('src="data:image/jpeg;base64,')[1].split('"')[0]
    return Image.open(io.BytesIO(base64.b64decode(data))).width


def test_local_photo_is_embedded_and_shrunk(tmp_path):
    make_photo(tmp_path / "solar.png")
    deck = tmp_path / "deck.html"
    deck.write_text('<img class="x" src="solar.png" alt="">', encoding="utf-8")

    result = run(deck, "--max-width", "1600")

    assert result.returncode == 0, result.stderr
    html = deck.read_text(encoding="utf-8")
    assert "solar.png" not in html
    assert embedded_width(html) == 1600


def test_template_photo_path_resolves_from_the_skill_folder(tmp_path):
    # Decks are copied out of the skill folder, but keep the template's photos/... paths.
    deck = tmp_path / "deck.html"
    deck.write_text('<img src="photos/pylon.jpg" alt="">', encoding="utf-8")

    result = run(deck)

    assert result.returncode == 0, result.stderr
    assert 'src="data:image/jpeg;base64,' in deck.read_text(encoding="utf-8")


def test_remote_photo_is_refused_and_deck_untouched(tmp_path):
    deck = tmp_path / "deck.html"
    original = '<img src="https://example.com/a.jpg" alt="">'
    deck.write_text(original, encoding="utf-8")

    result = run(deck)

    assert result.returncode != 0
    assert "download" in result.stderr.lower()
    assert deck.read_text(encoding="utf-8") == original


def test_missing_photo_is_reported_and_deck_untouched(tmp_path):
    deck = tmp_path / "deck.html"
    original = '<img src="nowhere.jpg" alt="">'
    deck.write_text(original, encoding="utf-8")

    result = run(deck)

    assert result.returncode != 0
    assert "nowhere.jpg" in result.stderr
    assert deck.read_text(encoding="utf-8") == original
