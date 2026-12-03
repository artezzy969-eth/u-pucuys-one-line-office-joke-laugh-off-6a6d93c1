#!/usr/bin/env python3
"""One-line office joke entry for make.fun.

Writes exactly one joke to entry.txt (MAKEFUN_OUTPUT_DIR or /output).
Stdlib only, no network.
"""

import os
from pathlib import Path

JOKE = "My badge opens the server room, the CEO's office, and the roof — but not the meeting I'm invited to, because I'm cleared for the company, just not the agenda."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
