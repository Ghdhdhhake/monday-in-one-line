#!/usr/bin/env python3
"""Entry program for make.fun contest "Monday, Reviewed in One Line".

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
