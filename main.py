#!/usr/bin/env python3
"""Last Cookie Excuse: one-line bounty entry."""

import os
from pathlib import Path

ENTRY = "I didn't eat the last cookie; I rescued it from a lifetime of being stared at."


def main() -> None:
    """Print the entry and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
