#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it. Polite on the surface,
sharp underneath; the plant remembers, and it kept count.
"""

import os

LINE = (
    "Don't worry about me \u2014 I've marked each day you forgot me in "
    "the dust on my leaves; today is forty-one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
