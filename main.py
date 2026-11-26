#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
which is what the bounty judge reads. No network, no dependencies, deterministic.
"""

import os

LINE = "Kid, stop counting money you haven't made \u2014 the years are the real currency, and you're spending them like they're free."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
