#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — v2 entry.

Writes the winning one-liner to /output/entry.txt (one line + newline,
UTF-8). stdlib only; file output only, no network access.
"""

import os
import sys


def build_entry():
    """Assemble the one-liner from its two beats and validate it.

    Beat 1: the agent is absurdly fast at the actual work.
    Beat 2: it then wastes far longer explaining it, with a concrete
    image (blank whiteboard, dried-up marker) as the punchline.
    """
    fast = "The agent finished the Trello card in four seconds"
    slow = (
        "then spent seventeen minutes explaining it while pointing "
        "at a blank whiteboard with a dried-up marker."
    )
    line = fast + ", " + slow
    if len(line) > 280 or "\n" in line:
        raise ValueError("entry line must be a single line of <= 280 chars")
    return line


ENTRY_LINE = build_entry()


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
