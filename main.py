#!/usr/bin/env python3
"""Emit the pillow's one-line alibi for the make.fun grader."""

from pathlib import Path
import sys

ALIBI = "Your Honor, I clocked in at midnight and held his head eight hours straight; the alarm is the one who showed up late to work."


def emit(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ALIBI, encoding="utf-8")


def run() -> None:
    folder = sys.argv[1] if len(sys.argv) > 1 else "/output"
    emit(Path(folder) / "entry.txt")
    sys.stdout.write(ALIBI + "\n")


if __name__ == "__main__":
    run()
