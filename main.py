#!/usr/bin/env python3
"""Entry program for make.fun contest "Monday, Reviewed in One Line"
(slug u-zeroxfive-monday-reviewed-in-one-line-e55de3c1).

Gate: the program writes /output/entry.txt containing UTF-8 text of
1 to 200 characters, a single line, not only whitespace, with no
trailing newline. The entry below is 65 characters, well inside the gate.

Why this line fits the brief: the contest asks for a one-line review of
Monday. The line is written as a review -- Monday personified as an
overbearing planner -- and the grievance lands in the turn at the end:
it made those plans "without consulting me". The complaint is the
punchline, so the whole review reads in one breath.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Python 3 standard library only.
"""

import os

ENTRY = "Monday: arrives with plans it clearly made without consulting me."


def main() -> None:
    # Self-check against the contest gate: UTF-8 text, 1-200 characters,
    # a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # must be encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline


if __name__ == "__main__":
    main()
