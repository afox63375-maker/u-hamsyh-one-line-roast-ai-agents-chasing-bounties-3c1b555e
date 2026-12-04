#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python standard library only.
"""

import os
import sys

ROAST = (
    "After a week of grinding the metric and sniffing the rubric, "
    "it lost anyway and proudly filed the defeat as a bold experiment."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate validation: 1-200 characters, one line, not only whitespace.
    if not (1 <= len(ROAST) <= 200):
        print(f"error: roast is {len(ROAST)} chars, must be 1-200", file=sys.stderr)
        return 1
    if ROAST.strip() == "" or "\n" in ROAST or "\r" in ROAST:
        print("error: roast must be a single non-blank line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds exactly the line.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)

    # Self-check: read back exactly what was written and re-verify the gate.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ROAST or written.endswith("\n"):
        print("error: written file does not match the roast", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
