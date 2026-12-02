#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun bounty entry.

Writes a single line (under 160 characters), the funniest excuse for
being late to work, to /output/entry.txt.

The line was chosen from five candidates drafted in the build session,
ranked on originality, emotional punch, fit to the prompt and
memorability. The winner: a lift traps the speaker with a colleague,
Pak Dedi, who turns the delay into an impromptu performance review and
docks the speaker's punctuality score — a concrete scene, a concrete
number (40 minutes), a named human the twist lands on, and a deadpan
one-line excuse with no setup and no moral.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the lift trapped me and Pak Dedi between floors, "
    "so he held a 40-minute performance review in there and docked my "
    "punctuality score."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 159


def validate_entry(text: str) -> None:
    """Fail loudly (non-zero exit) if the entry breaks the gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 159
    characters, not only white space; an invalid entry scores 0 and
    never reaches the judge, so refuse to write one.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
