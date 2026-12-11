"""Rebuild all 18 paper-figure examples safely.

Runs every ``NN_*.py`` script into a temporary staging folder, checks that each
PNG decodes with Pillow and each ``_caption.txt`` is non-blank UTF-8, and only
then copies the outputs into ``PAPER_FIGURE_OUT`` if set, otherwise this folder.
Exits non-zero on any failure.

Usage: ``python build_all.py``
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DEST = Path(os.environ.get("PAPER_FIGURE_OUT") or HERE)
EXPECTED = 18


def fail(message: str) -> None:
    """Print an error and exit with status 1."""
    print(f"build_all: FAILED - {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    scripts = sorted(HERE.glob("[0-9][0-9]_*.py"))
    if len(scripts) != EXPECTED:
        fail(f"expected {EXPECTED} example scripts, found {len(scripts)}")

    with tempfile.TemporaryDirectory(prefix="paper-figure-") as tmp:
        stage = Path(tmp)
        env = dict(os.environ, PAPER_FIGURE_OUT=str(stage), MPLBACKEND="Agg")
        for script in scripts:
            result = subprocess.run([sys.executable, str(script)], env=env,
                                    capture_output=True, text=True)
            if result.returncode != 0:
                fail(f"{script.name} exited {result.returncode}\n{result.stderr}")
            print(f"built {script.stem}")

        outputs: list[Path] = []
        for script in scripts:
            png = stage / f"{script.stem}.png"
            caption = stage / f"{script.stem}_caption.txt"
            if not png.is_file():
                fail(f"missing {png.name}")
            try:
                with Image.open(png) as img:
                    img.load()
            except Exception as exc:  # noqa: BLE001
                fail(f"{png.name} does not decode: {exc}")
            if not caption.is_file():
                fail(f"missing {caption.name}")
            try:
                text = caption.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                fail(f"{caption.name} is not UTF-8: {exc}")
            if not text.strip():
                fail(f"{caption.name} is blank")
            outputs += [png, caption]

        DEST.mkdir(parents=True, exist_ok=True)
        for path in outputs:
            shutil.copy2(path, DEST / path.name)
    print(f"build_all: OK - {EXPECTED} PNGs and {EXPECTED} captions written to {DEST}")


if __name__ == "__main__":
    main()
