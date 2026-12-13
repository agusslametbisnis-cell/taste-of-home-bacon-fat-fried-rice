#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick (make.fun).

Writes exactly one home-cooking line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Mom's fried rice tastes like home: she fries yesterday's rice in the "
    "bacon fat she swore she threw away, till each grain crackles and the "
    "whole kitchen smells like Sunday morning."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
