#!/usr/bin/env python3
"""Last Cookie Excuse: a one-line make.fun bounty entry.

Prints the entry and writes it to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default), so both a human
reading stdout and an automated grader reading the file get the exact
same single line.
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY = "I didn't eat the last cookie; I rescued it from a lifetime of being stared at."


def output_dir() -> Path:
    """Return the directory the grader expects ``entry.txt`` in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path) -> Path:
    """Write the entry (with a trailing newline) and return its path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def check() -> bool:
    """Sanity-check the entry: one line, non-empty, ends with a period."""
    return bool(ENTRY) and "\n" not in ENTRY and ENTRY.endswith(".")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the entry is a single well-formed line",
    )
    args = parser.parse_args(argv)

    if not check():
        print("entry failed its sanity check", file=sys.stderr)
        return 1
    if args.check:
        print("ok: one line, ready")
        return 0

    print(ENTRY)
    try:
        written = write_entry(output_dir())
        # Read it back so a silent partial write cannot pass unnoticed.
        if written.read_text(encoding="utf-8") != ENTRY + "\n":
            print("warning: entry.txt does not match the entry", file=sys.stderr)
            return 1
    except OSError as exc:  # stdout already carries the entry
        print(f"warning: could not write entry.txt: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
