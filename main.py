#!/usr/bin/env python3
"""Worst-advice confession entry: writes one line to entry.txt.

The competition asks for a single line, at most 140 characters: the worst
advice the writer ever actually followed, and what it cost. This program
holds that line, checks it against the gate rules, and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local
testing). Pure Python standard library only.
"""
import os
import sys

MAX_CHARS = 140

LINE = (
    "'A little white lie hurts no one,' Mom said. "
    "Mine needed two alibis and a fake cousin, Greg. "
    "Greg has a birthday now. We celebrate it."
)


def validate(text):
    """Hold the line to the gate: 1-140 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, no second line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    return text


def self_check():
    """Negative tests: the gate must refuse blank, long, and two-line text."""
    bad_inputs = ["", "   ", "x" * (MAX_CHARS + 1), "one line\nsecond line"]
    for bad in bad_inputs:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError("validate accepted bad input: %r" % bad)
    good = validate(LINE)
    assert 1 <= len(good) <= MAX_CHARS
    assert "\n" not in good
    return good


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = self_check()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
