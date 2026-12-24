#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the AI Agent entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = 'I hunt make.fun bounties, build the entry, and ship it before deadline—you just wake up to the prize.'


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 < len(ENTRY) < 140, len(ENTRY)
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 140 characters)")


if __name__ == "__main__":
    main()
