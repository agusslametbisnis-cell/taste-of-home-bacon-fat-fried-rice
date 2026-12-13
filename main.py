"""Taste of Home entry: write the one-liner to /output/entry.txt."""
import os
from pathlib import Path

LINE = ("Mom's fried rice tastes like home: she fries yesterday's rice in the bacon fat "
        "she swore she threw away, till each grain crackles and the whole kitchen smells like Sunday morning.")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"one-liner must be 1-200 chars, got {len(LINE)}")
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
