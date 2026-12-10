#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in a single sentence, to the
harness output file and echoes it on stdout.
"""

import os
import sys

JOKE = (
    "For six months I replied 'noted' to my boss Dana's 2 a.m. messages "
    "to look responsive, and now she schedules her insomnia around my replies."
)


def output_path() -> str:
    """Where the harness expects the entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = JOKE.strip()
    if not 1 <= len(text) <= 199:
        print(f"entry length {len(text)} outside gate 1..199", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read it back: a silent write failure must never look like success.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print(f"entry file mismatch at {path}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
