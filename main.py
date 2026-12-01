#!/usr/bin/env python3
"""One Word Monday — my Monday, in exactly one word.

My Monday, in one word: Relapse.

The weekend is the clean stretch — lie-ins, no alarm, no inbox — and
Monday is the relapse: back on the grind before I've even noticed the
fall. One word, seven letters, and it says the whole thing: I was doing
so well, and then Monday happened again.

The program writes that one word to ``entry.txt`` inside the output
directory, and nothing else.
"""

import os
import sys

# The single word that sums up my Monday.
WORD = "Relapse"


def main() -> int:
    """Write the word to <output dir>/entry.txt and exit 0."""
    if len(WORD.split()) != 1:
        raise ValueError("WORD must be exactly one word")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # One word, one trailing newline: 8 bytes, inside the 1-16 char gate.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(WORD + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
