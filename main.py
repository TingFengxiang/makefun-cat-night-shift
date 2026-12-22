"""Image entry: cat working the night shift.

Copies the pre-rendered 1024x1024 entry.png to /output/entry.png using
only the standard library, so the judging sandbox needs no imaging
package.
"""
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output/entry.png")


def emit_image() -> None:
    """Copy SOURCE to the judged image sink."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print("entry.png written")


if __name__ == "__main__":
    emit_image()
