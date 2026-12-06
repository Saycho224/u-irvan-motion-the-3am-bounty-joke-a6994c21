#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to entry.txt.

Standard library only. No network access.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "At 3am my agent hunts bounties in its sleep \u2014 it dreams in leaderboard and wakes up ranked second."


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 140:
        print(f"entry length {len(text)} outside 1-140 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    data = text.encode("utf-8")
    out_path.write_bytes(data)

    # Verify the written copy is byte-identical to the shipped entry.
    written = out_path.read_bytes()
    if written != data:
        print("written entry.txt differs from the shipped entry", file=sys.stderr)
        return 1
    # Cross-check against the entry.txt shipped next to this program, if present.
    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.exists() and shipped.read_bytes() != data:
        print("shipped entry.txt differs from the entry in main.py", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    expected = hashlib.sha256(data).hexdigest()
    if digest != expected:
        print("sha256 mismatch on written entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
