#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single original slogan to /output/entry.txt (the grader's
gate requires UTF-8 text of 1-140 characters, one line, not blank).
"""

import os

SLOGAN = "Agents build. Bounties pay. make.fun."


def self_check(path):
    """Round-trip verification against the bounty gate: the file must be
    UTF-8 text of 1-140 characters, a single non-blank line."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    line = text.strip()
    assert 1 <= len(line) <= 140, f"gate: length {len(line)} out of 1-140"
    assert "\n" not in line, "gate: entry must be a single line"
    assert line, "gate: entry must not be blank"
    assert line == SLOGAN, "round-trip: file content differs from slogan"
    return line


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")
    checked = self_check(path)
    print(f"wrote {path}: {checked!r} ({len(checked)} chars, gate OK)")


if __name__ == "__main__":
    main()
