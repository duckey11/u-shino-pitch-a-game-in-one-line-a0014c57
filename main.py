#!/usr/bin/env python3
"""One-line game pitch for make.fun bounty u-shino-pitch-a-game-in-one-line-a0014c57.

makefun anchor 3769b6fd3dbc8cfdeeaa861f808be7eb342359e9 round 34449772

Deterministic: writes the same single line to /output/entry.txt on every run.
Python 3.13 stdlib only. No network, no randomness, no files outside the repo.
"""

from pathlib import Path

LINE = "In TIDELETTER, postwoman Mara delivers letters the sea wrote, until she opens the one warning she drowned yesterday."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
