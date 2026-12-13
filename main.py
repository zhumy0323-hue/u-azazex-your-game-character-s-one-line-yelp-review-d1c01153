#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character about its player."""

import os
from pathlib import Path

# Two stars: loyal service, fatal inventory management.
ENTRY = (
    "★★☆☆☆ He hoards 214 health potions for 'just in case,' "
    "so I keep dying at full inventory — apparently saving them for my funeral."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
