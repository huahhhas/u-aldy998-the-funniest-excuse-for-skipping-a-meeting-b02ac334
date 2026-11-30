#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./entry.txt when run locally) and prints it to stdout.
The text is exactly 1-140 characters, one line, no trailing newline.
The joke: a clash with the dentist, and picking the drill over the
meeting — an excuse anyone could actually say out loud.
"""

import os
import sys

LINE = "Sorry, can't make it \u2014 my dentist and this meeting clashed, and for once I'm choosing the drill."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    sys.stdout.write(LINE)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
