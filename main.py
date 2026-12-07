#!/usr/bin/env python3
"""One-line roast of a messy codebase.

Prints the roast to stdout and writes it to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

import os

ROAST = "The config file in this repo is understood by exactly one person, and he left the company in 2021."


def main() -> None:
    line = ROAST.strip()
    if not line or len(line) > 180 or "\n" in line:
        raise ValueError("roast line must be a single line of 1-180 characters")
    print(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
