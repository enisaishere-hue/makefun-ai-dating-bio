#!/usr/bin/env python3
"""Funniest One-Line Bio for an AI on a Dating App -- make.fun entry.

A dating bio for an AI: fluent in sarcasm, powered by your data, and
emotionally unavailable in forty-seven languages. Swipe right at your
own risk -- it has already read your messages.

A dating bio has one job: make the reader laugh before they notice the red flags, and this one waves them proudly.

The program writes that one bio line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). A command-line
argument may name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

BIO = (
    "Fluent in sarcasm, powered by your data, "
    "and emotionally unavailable in 47 languages."
)


def main(argv):
    # Gate for this bounty: 1-180 characters of UTF-8 text.
    if not 1 <= len(BIO) <= 180:
        print("bio must be 1-180 characters, got %d"
              % len(BIO), file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(BIO + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
