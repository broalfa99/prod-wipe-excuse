#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

Writes the one-line excuse a developer blurts out the instant the
production database is gone to /output/entry.txt. The line was picked
from 12 fresh candidates, judged against the published judge brief:
on-subject first, then comic surprise, a real first-second blurt voice,
developer texture (the confirmation prompt), and a joke that lands
entirely inside the line. The competition gate requires UTF-8 text of
1-140 characters, not only whitespace, so the program refuses to write
anything outside that gate.
"""

LINE = (
    # The turn: the excuse is not "it was an accident" but the developer's
    # own confidence — the confirmation prompt asked, and confidence answered.
    "In my defence, it asked 'are you sure?' and I am a very confident person."
)


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly this line.
    back = open("/output/entry.txt", encoding="utf-8").read().rstrip("\n")
    if back != line:
        raise SystemExit("round-trip mismatch")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
