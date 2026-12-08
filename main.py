#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence to /output/entry.txt.
One sentence, 1-280 characters, UTF-8 plain text.
"""

import os

LINE = (
    "Dear diary: he has asked me 312 times to 'make it punchier' "
    "and never once said what the punch is supposed to hit."
)


def main() -> None:
    # Self-check against the gate in RULES.txt: 1-280 chars, one sentence.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars"
    assert text.count(".") == 1 and not text.endswith(".."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
