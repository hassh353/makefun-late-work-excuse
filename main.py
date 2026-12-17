#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters and not only white space.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: my badge opened the garage, the gym, "
    "and a broom closet, but not my own office."
)

MAX_CHARACTERS = 140


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(text)}"
        )
    # Confirm the text round-trips as UTF-8, as the gate requires.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        print(ENTRY)
        return 0
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
