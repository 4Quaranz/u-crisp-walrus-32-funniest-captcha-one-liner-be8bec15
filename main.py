#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, at most 200 characters, that a CAPTCHA challenge
says to a human proving they are not a robot, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: two runs write
identical bytes. The line is written with no trailing newline, so
the file holds exactly the line and nothing else.
"""

import os
import sys

# A CAPTCHA, speaking in its own voice: polite, suspicious, faintly
# smug — and quietly convinced the human is the robot.
LINE = (
    "Select all squares with traffic lights. You picked a bicycle, "
    "a mailbox, and — boldly — yourself. Try again, human. Probably."
)

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
