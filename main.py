#!/usr/bin/env python3
"""The Hundredth Customer — a four-line game pitch for
The Hundred-Play Pitch Jam.

Writes the pitch (exactly four lines: Name, Hook, Core loop,
Why replay) as UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only; no network; deterministic output.
"""

import os

PITCH = """Name: The Hundredth Customer
Hook: You run the last ramen stall at the edge of the world, where every customer is a god in disguise and the wrong order ends the world.
Core loop: In your first 30 seconds you read three tells — a trembling spoon, a borrowed coat, a shadow with too many elbows — then cook one bowl from six ingredients before the broth boils over.
Why replay: 100 gods, each with a secret order that only appears after you have served them wrong once, and the menu rewrites itself every dawn from what you got wrong.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate: the bounty requires exactly 4 lines, 1-800 chars, <=120 words,
    # non-whitespace. Fail loudly instead of shipping a bad entry.
    lines = PITCH.strip().splitlines()
    assert len(lines) == 4, f"pitch must be 4 lines, got {len(lines)}"
    assert 1 <= len(PITCH.encode("utf-8")) <= 800, "pitch must be 1-800 bytes"
    assert len(PITCH.split()) <= 120, "pitch must be <=120 words"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print(f"wrote {path} ({len(PITCH.encode('utf-8'))} bytes, "
          f"{len(PITCH.split())} words)")


if __name__ == "__main__":
    main()
