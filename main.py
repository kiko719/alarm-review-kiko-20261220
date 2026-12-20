#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review: one line, at most 140 characters."""

import os

LINE = 'Five stars: it woke me at six, survived being thrown at 6:01, and was still smugly right about Monday.'
MAX_CHARS = 140


def validate(line):
    assert line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert "  " not in line, "no double spaces"
    assert all(word.strip(".,:;!?") for word in line.split()), "no empty words"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return len(line)


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
