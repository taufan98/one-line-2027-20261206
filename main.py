#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty u-coral-puffin-64-5894-one-line-2027-20187d89.

Writes a single sharp, bold sentence of at most 200 characters predicting
Bitcoin in 2027 to /output/entry.txt. The entry is the entire program's
output: one sentence, no trailing newline, so the gate counts exactly the
text of the prediction.
"""

import os

ENTRY = (
    "In 2027, Bitcoin crosses $250,000 \u2014 and the same bankers who called "
    "it a scam will sell it to your pension fund as 'digital gold'."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
