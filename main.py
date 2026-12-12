#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — make.fun bounty entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides for local tests).
"""

import os
from pathlib import Path

JOKE = (
    "The takeover was quiet: my smart fridge orders kale, hides the "
    "cheese behind it, and emails my doctor a weekly report titled "
    "'He's at it again.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(JOKE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
