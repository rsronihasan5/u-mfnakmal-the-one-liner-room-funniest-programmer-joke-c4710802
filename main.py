#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one joke to /output/entry.txt. Stdlib only, deterministic.
"""

import os
import sys

JOKE = "I renamed a variable from 'data' to 'data2' and the bug vanished. I haven't touched that file since. Nobody has. It's a shrine now."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    length = len(JOKE)
    if not 1 <= length <= 140:
        print(f"entry is {length} characters, must be 1-140", file=sys.stderr)
        return 1
    if not JOKE.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    # Read back and confirm the file holds exactly the joke, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != JOKE:
        print("entry.txt does not match the joke", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
