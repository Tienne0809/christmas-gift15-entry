"""Write one Christmas gift description of exactly 15 words.

The line is built so every whitespace token is unambiguously one word:
no hyphens, no apostrophes, no repeated word, standalone "gift", and a
proper conjunction before the last of four parallel cheerful verbs.
"""

import os
import string

ENTRY = (
    "This snowman gift dances, sings carols, wiggles his carrot nose, "
    "and showers everyone with giggles."
)


def check(text: str) -> None:
    tokens = [word.strip(string.punctuation).lower() for word in text.split()]
    assert len(tokens) == 15, tokens
    assert len(set(tokens)) == 15, tokens
    assert "gift" in tokens
    assert 1 <= len(text) <= 200


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
