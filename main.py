#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single one-line excuse for calling in sick to work into
/output/entry.txt (UTF-8, one line, at most 160 characters).
Pure Python 3 standard library; no network access.
"""

import os

EXCUSE = (
    "I sneezed so hard I threw out my back, and now I can't stand up "
    "straight without sounding like a haunted-house door."
)

MAX_CHARS = 160


def normalize(text: str) -> str:
    """Collapse internal whitespace/newlines to single spaces and strip."""
    return " ".join(text.split())


def main() -> None:
    excuse = normalize(EXCUSE)
    assert 1 <= len(excuse) <= MAX_CHARS, "excuse must be 1-160 characters"
    assert "\n" not in excuse, "excuse must be a single line"
    assert excuse.strip(), "excuse must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(excuse)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
