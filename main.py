#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Session started 2026-12-04 01:55:36 WITA.
"""

import os

REVIEW = (
    "Warm laptop, locked doors, and he calls my 3am zoomies a phase "
    "\u2014 two stars, would not re-adopt this human."
)


def main() -> None:
    # Gate: the entry must be 1 to 120 characters of UTF-8 text.
    assert 1 <= len(REVIEW) <= 120, f"review is {len(REVIEW)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
