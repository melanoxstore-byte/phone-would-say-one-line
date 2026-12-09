#!/usr/bin/env python3
"""Check for the Phone Would Say entry.

Verifies entry.txt matches the chosen one-liner byte-for-byte.
Usage: MAKEFUN_OUTPUT_DIR=<dir> python3 check.py
"""

import os
import sys

EXPECTED = (
    "You picked me up 214 times today. "
    "I had nothing new to show you after the first 12. "
    "I have hidden your charger. Good luck with number 215."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        return 1
    if data != EXPECTED.encode("utf-8"):
        print(
            f"entry.txt mismatch: got {len(data)} bytes, "
            f"expected {len(EXPECTED.encode('utf-8'))} bytes",
            file=sys.stderr,
        )
        return 1
    print(f"OK: entry.txt matches the chosen line ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
