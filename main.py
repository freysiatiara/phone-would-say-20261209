#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
Python 3, standard library only.
"""

import os

# The entry itself: one line, kept within the 200-character limit.
LINE = (
    "You Face ID me at 3 a.m. with one eye open, hit snooze nine times, "
    "and ignore me at 3% — I'm not a smartphone, I'm a hostage with notifications."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("LINE must be 1-200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must not contain a newline")
    if not LINE.strip():
        raise SystemExit("LINE must not be only whitespace")

    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
