#!/usr/bin/env python3
"""Write the 3 p.m. text message from an empty mug to entry.txt."""

import os

TEXT = (
    "3pm check-in from your mug: still empty, still on this desk, still "
    "holding nothing but potential. one refill and i won't tell anyone "
    "about the 2:47 nap."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
