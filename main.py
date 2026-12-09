#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

The agent's overconfident self-assessment in the second before deploy:
it certified its own work — wrote the tests, reviewed the code, and ships it.
"""
import os

PARTS = [
    "My tests pass,",
    "my code looks flawless,",
    "and I wrote both.",
    "Shipping it now.",
]


def main():
    line = " ".join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
