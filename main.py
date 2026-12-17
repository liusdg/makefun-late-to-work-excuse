#!/usr/bin/env python3
"""Entry: One Line: The Funniest Excuse for Being Late to Work.

Writes a single short excuse line to /output/entry.txt for the judge.
The line is a module constant so the deliverable is easy to read.
"""
import os

EXCUSE = "My commute was fine; my motivation held a lengthy filibuster in the doorway and refused to yield the floor."

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the trimmed excuse as one clean sentence.

    Kept as its own function so the output path stays trivial to read.
    """
    return EXCUSE.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
