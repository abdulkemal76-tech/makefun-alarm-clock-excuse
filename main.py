#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the clock's excuse, one line of at most 100 characters,
to /output/entry.txt. Standard library only.
"""

import os

EXCUSE = (
    "I rang at 6:47, but your cat sat on me, "
    "and cats outrank clocks. It's in the contract."
)

MAX_CHARS = 100
# Grader path; override with ENTRY_OUTPUT only for local testing.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the excuse."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != expected:
        raise SystemExit(f"read-back mismatch: {written!r} != {expected!r}")
    if len(written) > MAX_CHARS:
        raise SystemExit(f"written file is {len(written)} chars, over the cap")


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("excuse is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    verify_written(OUTPUT_PATH, line)
    print(f"wrote and verified {len(line)} characters in {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
