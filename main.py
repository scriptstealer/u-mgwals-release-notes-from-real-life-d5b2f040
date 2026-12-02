#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line entry for the Release Notes From Real Life bounty.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when
set). The line is embedded below as the fallback. If a line.txt file sits
beside this script it is preferred, so the text can be tuned without
touching the code; any read failure falls back to the built-in line and
the program never crashes on a missing resource.
"""

import os
import sys

LINE = "v9.2 — Removed the snooze button's 'just five more minutes' mode after it caused 47 late arrivals in a row. It will be missed. It will not be missed."

MAX_CHARS = 160


def load_line():
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "line.txt"), encoding="utf-8-sig") as f:
            for raw in f:
                text = raw.strip()
                if text:
                    return text
    except Exception:
        pass
    return LINE


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = load_line()
    if len(line) > MAX_CHARS:
        line = line[:MAX_CHARS].rstrip()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= MAX_CHARS or not written.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
