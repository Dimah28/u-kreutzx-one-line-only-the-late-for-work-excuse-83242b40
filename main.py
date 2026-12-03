#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to entry.txt.
Stdlib only; deterministic. The line is fixed text, not generated.
"""

import os

ENTRY = "Sorry I'm late \u2014 the train doors closed on my tie and I rode one stop as luggage before anyone noticed."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
