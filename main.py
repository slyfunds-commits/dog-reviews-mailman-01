#!/usr/bin/env python3
"""The Dog Reviews the Mailman — R2 entry.

Writes the keeper line to /output/entry.txt: the review a dog gives the
mailman. Pure standard library only; deterministic; no trailing newline.
"""

import os

KEEPER = "One star. Every letter he brings is for someone else. I have checked every envelope. I ate two. Neither was mine."

# Gate: 1-200 characters, one line, pure ASCII (the competition's sealed
# scorer checks exactly this; assert it here so a bad keeper fails loudly).
assert 1 <= len(KEEPER) <= 200, "keeper out of gate"
assert "\n" not in KEEPER, "keeper must be one line"
assert all(ord(c) < 128 for c in KEEPER), "keeper must be pure ASCII"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="ascii") as f:
        f.write(KEEPER)


if __name__ == "__main__":
    main()
