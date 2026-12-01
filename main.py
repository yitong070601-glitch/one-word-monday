"""One Word for Monday.

The entry program for make.fun's "One Word for Monday" bounty
(u-jackxyz72-one-word-for-monday-b652034d).

It writes one word -- a replacement name for Monday -- to
/output/entry.txt. The word is fixed text: the program is
deterministic, takes no input, reads nothing from the network, and
writes exactly one word of 6 characters.
"""

import os

LINE = "Munday"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one word, 6 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
