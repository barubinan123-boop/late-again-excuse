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


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
