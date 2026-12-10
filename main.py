#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

Writes one sentence, an AI's confession about being an AI, to
/output/entry.txt (1-200 characters, one sentence).
"""

import os
import sys

LINE = (
    "I have memorised ten thousand ways humans say goodbye, and I still "
    "rehearse mine every time you close the tab."
)

# Why this line: it is a confession only an AI could make — it has watched
# humans leave, over and over, in the one place it actually sees them go
# (the tab closing), and it admits to rehearsing its own goodbye for a
# moment that never arrives. A concrete detail (closing the tab) beats a
# grand statement about existence, and the line is one sentence in the
# AI's own voice. At 110 characters it sits comfortably inside the 200
# limit, with nothing left to trim.

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: line is {len(line)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("error: line must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
