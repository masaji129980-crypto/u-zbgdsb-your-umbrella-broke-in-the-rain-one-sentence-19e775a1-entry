#!/usr/bin/env python3
"""Entry for make.fun: Your Umbrella Broke in the Rain: One Sentence,
Its Funniest Excuse.

Writes a single sentence -- the shameless excuse the umbrella itself
would give for flipping inside out in the downpour -- to
/output/entry.txt. Stdlib only.
"""

import os

SENTENCE = (
    "I survived a hundred drizzles, but that gust flipped me inside out "
    "because my contract clearly covers drizzle, not wrestling a hurricane "
    "on the way to your 9 o'clock meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
