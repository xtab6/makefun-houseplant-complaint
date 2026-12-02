#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a week
without water to <output>/entry.txt. Python 3 standard library only; no
network access, no input files, fully deterministic.
"""

import os
import shutil
import sys

ENTRY = "I've been drinking my own condensation for a week. Your shower steam tastes like betrayal."
# Verified: 90 chars / 90 bytes, 15 words, one line — inside the 1-140 char, <=20 word gate.

MAX_CHARS = 140
MAX_WORDS = 20


def output_dir():
    """Grader output directory; /output unless MAKEFUN_OUTPUT_DIR says otherwise."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clean_output_dir(path):
    """Empty the output folder's contents; never remove the folder itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def validate(text):
    """Gate the line exactly as the competition's sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is over the %d-word cap" % MAX_WORDS)
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out = output_dir()
    clean_output_dir(out)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("round-trip mismatch: entry.txt does not match ENTRY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
