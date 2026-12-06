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

TOPICS = ("bitcoin", "gold", "ai")


def validate(line: str) -> None:
    """Gate mirror: 1-200 chars, not whitespace-only, one sentence, on topic."""
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    assert line.rstrip().endswith("."), "entry must be a single sentence"
    assert line.count(".") == 1, "entry must be one sentence, not several"
    lowered = line.lower()
    assert "2027" in lowered, "entry must predict 2027"
    assert any(topic in lowered for topic in TOPICS), (
        "entry must predict Bitcoin, gold or AI"
    )


def main() -> None:
    line = ENTRY.strip()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
