#!/usr/bin/env python3
"""Write the one-line make.fun entry into the chosen output directory."""

import os
import sys
from pathlib import Path

ENTRY = "★☆☆☆☆ You quit when the boss hit 2%. I was the boss. I am still at 2% in your save file, waiting."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), file=sys.stderr)


if __name__ == "__main__":
    main()
