"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat
on Your Shoes.

Writes exactly one line -- the excuse you would text your boss,
teacher or friend -- to /output/entry.txt, as required by the
competition harness (program/v1, Python 3.13, standard library
only). The gate requires UTF-8 text of 1 to 159 characters, not
only white space, on a single line.
"""

import os

EXCUSE = (
    "Sorry, running late — my cat sat on both shoes till they "
    "were warm, took them hostage, sent proof of life via slow "
    "blink, and ransom talks stalled on treats."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 159, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
