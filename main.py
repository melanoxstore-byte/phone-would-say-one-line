#!/usr/bin/env python3
"""Phone Would Say — make.fun one-liner entry.

Writes the chosen one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line must be byte-identical to the chosen text (138 chars, in the
1-200 char window).
"""

import os
import sys

LINE = (
    # Craft note: the three numbers are one arc — 214 pickups (the
    # complaint), 12 (the phone gave up early), 215 (the revenge is
    # already scheduled, so the loop never ends).
    "You picked me up 214 times today. "
    "I had nothing new to show you after the first 12. "
    "I have hidden your charger. Good luck with number 215."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} outside 1-200 window", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
