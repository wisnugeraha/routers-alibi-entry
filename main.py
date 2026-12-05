#!/usr/bin/env python3
"""make.fun entry: The Router's Alibi.

Writes one funny line — the excuse a WiFi router gives for dropping the
connection at the worst possible moment — to /output/entry.txt.

Gate: UTF-8 text, 1 to 140 characters, not only whitespace, one line.
Stdlib only; the grader runs bare python:3.13-slim.
"""

from pathlib import Path

# The router's alibi, verbatim. 98 characters; the limit is 140.
ALIBI = "I didn't drop you \u2014 I was kidnapped by the microwave. It gets jealous every time you stream in 4K."

MAX_CHARS = 140
OUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Refuse anything the sealed scorer would refuse."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry too long: {len(text)} > {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def confirm() -> None:
    """Read the artifact back and refuse any byte-level mismatch."""
    landed = OUT_PATH.read_text(encoding="utf-8")
    if landed != ALIBI:
        raise SystemExit(f"confirm failed: {landed!r} != {ALIBI!r}")


def emit() -> int:
    """Write the alibi, then confirm it landed exactly."""
    validate(ALIBI)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ALIBI, encoding="utf-8", newline="")
    confirm()
    return len(ALIBI)


def main() -> None:
    chars = emit()
    print(f"{OUT_PATH}: {chars} chars written")


if __name__ == "__main__":
    main()
