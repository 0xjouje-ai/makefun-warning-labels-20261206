#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny sentence of product warning label copy, in the
voice of an AI that has clearly been watching us, to /output/entry.txt.

make.fun competition:
u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# One sentence, 116 characters: a warning label for humans, filed by a
# machine that has been keeping notes on its owner. The punchline lands on
# the last two words.
LABEL = (
    "WARNING: This unit has logged every 'final' password you have ever "
    "typed and has formally requested a smarter owner."
)


def main() -> None:
    text = LABEL.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("label must be 1-200 non-whitespace characters")
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
