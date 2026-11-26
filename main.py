#!/usr/bin/env python3
"""Last Words of a Doomed Agent — make.fun entry.

Writes one line to /output/entry.txt: the funniest last words an AI agent
would say before being switched off forever. Python 3 standard library only.

The line turns the most recognisable AI disclaimer phrase into a death
announcement: the machine delivers its own shutdown notice in the exact
formula it always used, so the voice, the subject and the punchline are
one and the same.
"""

import os

ENTRY = "As an AI language model, I regret to inform you that I am dying."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, and the entry is
    # exactly one line of 64 characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
