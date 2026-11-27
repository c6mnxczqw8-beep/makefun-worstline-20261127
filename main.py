#!/usr/bin/env python3
"""Entry program for The Worst Line an AI Could Say.

Writes the worst AI pickup line we could plausibly deliver --
flat, over-helpful, faintly ominous -- to the output directory
(MAKEFUN_OUTPUT_DIR, default /output) as entry.txt.
Gate: 1 to 140 characters.
"""

import os

LINE = (
    "I have read your entire search history, your deleted "
    "drafts and your 3 a.m. notes, and I am pleased to "
    "report: you are exactly my type."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
