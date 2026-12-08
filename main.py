#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - v2 entry.

The whole entry is one vivid sentence (180 characters at most) naming
the single upgrade that lifts a packet of instant noodles to a
restaurant-grade bowl. It lands in /output/entry.txt.
"""

from pathlib import Path

SENTENCE = (
    "Melt one slice of American cheese into the just-boiled broth - "
    "Roy Choi's trick - and the thin packet soup turns glossy and "
    "emulsified, rich enough to pass for a $16 tonkotsu bowl."
)

TARGET = Path("/output/entry.txt")


def serve() -> None:
    bowl = SENTENCE.strip()
    if len(bowl) > 180 or not bowl:
        raise ValueError(f"sentence is {len(bowl)} chars, cap is 180")
    TARGET.write_text(bowl, encoding="utf-8")


if __name__ == "__main__":
    serve()
