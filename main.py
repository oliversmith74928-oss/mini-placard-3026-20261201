#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 remote control.

Writes one single-sentence curatorial label to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "Remote control, 2026: a handheld infrared wand used to command "
    "the household television from the sofa, its most-used buttons worn "
    "smooth by thumbs that pressed them without looking while its owner "
    "searched, with growing urgency, for the one button that would make "
    "the noise stop."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the 279-character sentence and nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
