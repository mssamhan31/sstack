"""Embed every photo in an html-deck as a data: URI, so the deck stays one self-contained file.

While drafting, point <img src="..."> at any image file: a stock photo you downloaded, or one of the
skill's own photos/ (for example photos/pylon.jpg). Then run, from PowerShell:

    python inline_photos.py <deck.html> [--max-width 1600] [--quality 72]

Each photo is shrunk to the maximum width, saved as JPEG and written into the deck in place.
Relative paths are looked up beside the deck first, then in the html-deck skill folder.
Web links are refused: download the photo first, so the deck never hotlinks.
"""
import argparse
import base64
import io
import re
import sys
from pathlib import Path

from PIL import Image

SKILL_DIR = Path(__file__).resolve().parent.parent
IMG_SRC = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+)(")', re.IGNORECASE)


def find_photo(src, deck_dir):
    """Return the image file a src points to, or None if it cannot be found."""
    path = Path(src)
    candidates = [path] if path.is_absolute() else [deck_dir / path, SKILL_DIR / path]
    return next((p for p in candidates if p.is_file()), None)


def to_data_uri(path, max_width, quality):
    """Shrink a photo to max_width and return it as a JPEG data: URI."""
    image = Image.open(path).convert("RGB")
    if image.width > max_width:
        image = image.resize((max_width, round(image.height * max_width / image.width)), Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=quality, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("deck", type=Path)
    parser.add_argument("--max-width", type=int, default=1600)
    parser.add_argument("--quality", type=int, default=72)
    args = parser.parse_args()

    html = args.deck.read_text(encoding="utf-8")
    srcs = [m.group(2) for m in IMG_SRC.finditer(html) if not m.group(2).startswith("data:")]

    # Check every photo before changing anything, so a failed run leaves the deck as it was.
    problems, found = [], {}
    for src in srcs:
        if re.match(r"https?://", src):
            problems.append(f"{src}: web link. Download the photo, then point src at the file.")
        elif (path := find_photo(src, args.deck.parent)) is None:
            problems.append(f"{src}: file not found beside the deck or in the skill folder.")
        else:
            found[src] = path
    if problems:
        print("Nothing changed.\n" + "\n".join(problems), file=sys.stderr)
        return 1

    uris = {src: to_data_uri(path, args.max_width, args.quality) for src, path in found.items()}
    html = IMG_SRC.sub(lambda m: m.group(1) + uris.get(m.group(2), m.group(2)) + m.group(3), html)
    args.deck.write_text(html, encoding="utf-8")
    print(f"Embedded {len(uris)} photo(s); deck is now {len(html) / 1024 / 1024:.1f} MB.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
