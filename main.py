#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single funny excuse line to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

EXCUSE = (
    "Sorry - I got stuck behind a hearse, a parade, and a man walking "
    "a tortoise, and somehow the tortoise was the one setting the pace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = EXCUSE.strip()
    # Gate: the entry must be 1-140 characters, a single non-blank line.
    if not line or len(line) > 140 or "\n" in line:
        raise ValueError("excuse line fails the 1-140 character gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
