#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The excuse is a fixed string: deterministic output, no network, no input.
Writes to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to a repo-relative
output/ directory only if the env var path cannot be written.
"""

import os

EXCUSE = (
    "I had it ready Tuesday, then my laptop died, and I've spent three "
    "days watching a tracking page insist the charger is 'out for delivery'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        if not out_dir:
            raise OSError("MAKEFUN_OUTPUT_DIR not set")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)


if __name__ == "__main__":
    main()
