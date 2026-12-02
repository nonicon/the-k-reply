#!/usr/bin/env python3
"""The K Reply — entry for "The Worst Excuse for Replying k to a
Three-Paragraph Message" (make.fun).

Writes a single one-line excuse to /output/entry.txt.

Standard library only: no third-party packages, no network access.
"""

import os

# The entry text: a single line of 129 characters, UTF-8 encoded.
ENTRY = (
    "I drafted 900 words, cried a little, reread it, and realized "
    "every version ended with me proposing \u2014 so I scrolled up "
    "and typed k."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Gate self-check: 1 to 280 characters, not only whitespace, one line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
