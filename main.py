#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: the housecat's
apology for knocking a full cup of coffee onto a keyboard, with
zero genuine regret. Stdlib only.
"""

import os

SENTENCE = (
    "Sorry about your coffee all over the keyboard, but the cup was "
    "perched on the edge like an offering and the warm keys were "
    "clearly begging for a bath."
)


def main():
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
