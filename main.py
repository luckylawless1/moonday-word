#!/usr/bin/env python3
"""One Word for Monday - entry program.

Writes the single replacement word for Monday, "Moonday", to
/output/entry.txt. The word reads as a name (the moon's own day,
just like the original), is easy to say out loud and to remember
after hearing it once, and slides into any sentence where the
word Monday would go: "See you on Moonday."
"""

from pathlib import Path

WORD = "Moonday"
OUTPUT_PATH = Path("/output/entry.txt")


def check_word(word: str) -> None:
    """Guard the gate: one word, 1 to 20 characters, no spaces."""
    if not word or len(word) > 20:
        raise ValueError("the word must be 1 to 20 characters")
    if any(ch.isspace() for ch in word):
        raise ValueError("the word must be a single word, no spaces")


def main() -> None:
    check_word(WORD)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
