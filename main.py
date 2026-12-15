#!/usr/bin/env python3
"""Missed the 9 AM Call - best one-line excuse entry.

Writes one excuse line (1-120 chars, ASCII) to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only.
"""

import os
import sys
from pathlib import Path

EXCUSE = "I joined at 8:59, sat muted in Zoom's waiting room, and nodded at my own face until 9:47."


def main() -> int:
    if not (1 <= len(EXCUSE) <= 120):
        print(f"excuse length {len(EXCUSE)} out of range 1-120", file=sys.stderr)
        return 1
    if not EXCUSE.isascii() or "\n" in EXCUSE:
        print("excuse must be single-line ASCII", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="ascii")
    read_back = target.read_bytes()
    if read_back != EXCUSE.encode("ascii") or read_back.endswith(b"\n"):
        print("read-back mismatch or trailing newline", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
