#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short, straight-faced excuse for being late to work to
/output/entry.txt. Fully deterministic and offline: the line is fixed
in this file, so every run produces byte-identical output.
"""

import os

LINE = (
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
    # not only white space. This line is 125 characters, no trailing
    # spaces, single line.
    "Sorry I'm late, my coffee machine went on strike this morning, "
    "and I refuse to cross a picket line before I've had coffee."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
