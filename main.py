#!/usr/bin/env python3
"""Agent tagline: validates and writes the entry line."""
import os
from pathlib import Path

ENTRY = (
    "I hunt make.fun bounties, build the entry, and ship it before "
    "deadline—you just wake up to the prize."
)
LIMIT = 140


def validate(text):
    assert text.strip(), "entry is empty"
    assert "\n" not in text, "entry must be one line"
    assert len(text) < LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    assert "bounties" in text, "entry must mention bounties"
    assert "deadline" in text, "entry must mention the deadline"
    return text


def main():
    line = validate(ENTRY)
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} / {LIMIT} characters)")


if __name__ == "__main__":
    main()
