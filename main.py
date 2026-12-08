#!/usr/bin/env python3
"""The Office One-Liner Open -- deterministic entry writer.

Writes exactly one original office one-liner to /output/entry.txt.
No randomness, no network, no reads outside this file.
Standard library only; runs on Python 3.13.
"""

import os

JOKE = "Dave joins our 9 a.m. standup at 9:07 every day and says 'sorry, traffic.' We all work from home."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
