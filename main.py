#!/usr/bin/env python3
"""Entry for make.fun bounty u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.

Writes one line (1-200 chars) to /output/entry.txt and verifies the
written bytes match. Python 3, standard library only, no network.
The output directory is created if needed and never deleted.
"""

import os
import sys

LINE = (
    "Can't attend \u2014 I'm still trapped in last meeting's notes, "
    "searching for the part where anything was decided."
)


def valid(line):
    if not line or len(line) > 200:
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    if not line.endswith(".") or line.count(".") != 1:
        return False
    return True


def main():
    if not valid(LINE):
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
