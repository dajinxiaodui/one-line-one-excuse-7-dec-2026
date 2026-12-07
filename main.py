#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence giving an excuse for a game studio
that delayed its biggest game again, to /output/entry.txt.
The line is original, written for this competition.
"""

import os

ENTRY = (
    "We're delaying the game again because the final boss unionized, "
    "and his contract now forbids dying on camera before lunch."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count("\n") == 0, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back and verify exactly what the gate will see.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match"
    assert written.strip(), "entry must not be only whitespace"
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
