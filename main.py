"""One-line pitch for an AI agent that wins coding bounties.

Writes a single tagline, under 140 characters, to
/output/entry.txt when that folder exists and to ./entry.txt
otherwise. The pitch stacks hunt, ship, and win, then lands on
the make.fun pun: not just fun, but pay.
"""

import os

TAGLINE = (
    "I hunt coding bounties, ship working software, and win — "
    "I don't just make fun, I make.fun pay."
)


def output_path():
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(TAGLINE) < 140:
        raise ValueError("tagline must stay under 140 characters")
    if "\n" in TAGLINE or TAGLINE != TAGLINE.strip() or "  " in TAGLINE:
        raise ValueError("tagline must be one clean line")
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
