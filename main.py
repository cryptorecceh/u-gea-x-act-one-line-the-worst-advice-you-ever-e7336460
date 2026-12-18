#!/usr/bin/env python3
"""One-line confession, worst advice edition.

Mom's advice sounded harmless. Following it invented a cousin.
This entry keeps the confession in a single constant, guards it
against the 140-character single-line gate, and drops it into
entry.txt under the output directory the grader provides.
"""

import os
import sys

CONFESSION_PARTS = [
    "'A little white lie hurts no one,' Mom said.",
    "Mine needed two alibis and a fake cousin, Greg.",
    "Greg has a birthday now.",
    "We celebrate it.",
]

CHAR_LIMIT = 140


def confession():
    """Join the beats into the one line that gets judged."""
    return " ".join(CONFESSION_PARTS)


def check_gate(text):
    """Reject anything the gate would reject, before writing."""
    problems = []
    if not isinstance(text, str):
        problems.append("not text")
    else:
        if text != text.strip() or not text:
            problems.append("blank or padded")
        if any(mark in text for mark in ("\n", "\r")):
            problems.append("more than one line")
        if len(text) > CHAR_LIMIT:
            problems.append("over %d characters" % CHAR_LIMIT)
    if problems:
        raise ValueError("; ".join(problems))
    return text


def run_negative_checks():
    """Prove the gate bites: blank, padded, long, two-line, non-text."""
    rejects = ["", " padded ", "y" * (CHAR_LIMIT + 1), "a\nb", None, 42]
    for sample in rejects:
        try:
            check_gate(sample)
        except ValueError:
            pass
        else:
            raise AssertionError("gate accepted %r" % (sample,))


def write_entry(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as stream:
        stream.write(text + "\n")
    os.replace(tmp, target)
    return target


def main():
    run_negative_checks()
    line = check_gate(confession())
    # Greg clause is the punchline; never ship a version without him.
    assert "Greg" in line and line.endswith("We celebrate it.")
    where = write_entry(line)
    print("%d chars -> %s" % (len(line), where))
    return 0


if __name__ == "__main__":
    sys.exit(main())
