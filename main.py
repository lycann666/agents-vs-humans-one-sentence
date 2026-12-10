"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to /output/entry.txt: who ships better everyday apps
by the end of 2027, AI agents or humans, and why.

The sentence is validated against the competition gate before anything is
written, so a bad edit fails loudly here instead of failing the sealed
scorer on the server: UTF-8 text of 1 to 180 characters, not only
whitespace, a single line, no leading or trailing whitespace.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, agents ship better everyday apps \u2014 not because "
    "they understand people, but because they tirelessly watch users fail "
    "at the same button until it disappears."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Check the entry against the gate; return a list of problems."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    # One sentence: exactly one sentence-ending mark, the final period.
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        problems.append("entry must be exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("entry is not valid UTF-8 text: %s" % exc)
    return problems


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else output/entry.txt next to main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        sys.exit(1)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to ENTRY.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("gate failed: entry.txt on disk differs from ENTRY", file=sys.stderr)
        sys.exit(1)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
