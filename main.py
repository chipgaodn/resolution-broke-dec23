#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

import os

LINE = (
    "I resolved to quit doomscrolling, so at 12:01 I bought a phone "
    "lockbox—and spent the night watching unboxing videos for it on my tablet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
