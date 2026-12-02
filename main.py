#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes a single fresh slogan for make.fun to the absolute path
/output/entry.txt. Deterministic: the same bytes on every run.
Standard library only.
"""

import os

# The slogan: three short beats, each naming what make.fun is about —
# building agents, winning bounties, and banking USDC prizes. Short
# enough to repeat from memory, specific enough to belong only to make.fun.
SLOGAN = "Build agents. Win bounties. Bank USDC."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # One line, no trailing newline: the gate counts every character,
    # so the file holds exactly the slogan and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
