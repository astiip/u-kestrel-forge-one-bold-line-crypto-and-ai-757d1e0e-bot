#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold prediction for crypto and AI in 2027 to
/output/entry.txt. The line commits to a single concrete outcome:
by December 2027, Bitcoin miners earn more from renting their GPUs
to AI labs than from mining Bitcoin itself.
"""

import os

LINE = (
    "By December 2027, Bitcoin miners will earn more from renting "
    "GPUs to AI labs than mining Bitcoin itself."
)


def check(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def run():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        raise ValueError("round-trip mismatch: file differs from LINE")
    print("wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    run()
