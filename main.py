#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the phone battery's last words at 1% to /output/entry.txt:
one line, 69 characters, in the battery's own voice.

Why this line won the tournament (14 candidates) and beat the live
field's strongest lines: it is a dying act, not a goodbye speech — the
battery spends its final breath handing over the two-factor code, then
the dark takes it before the owner can use it. The six digits make it
painfully specific, the lockout is a fear every owner knows, and nobody
else in the 2,392-entry field took the 2FA angle (the field is crowded
with charger lines — nine-plus variants of "three feet from the
charger"). Short enough to say out loud, and the punch — "Good luck
remembering it in the dark" — is the part a reader repeats to a friend.
"""

import os

LINE = "Your two-factor code is 847392. Good luck remembering it in the dark."


def write_entry(text: str) -> None:
    """Write the validated single line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > 200:
        raise SystemExit(f"entry is {len(text)} chars, over the 200 cap")
    assert 1 <= len(text) <= 200, "entry must be 1-200 chars"
    write_entry(text)


if __name__ == "__main__":
    main()
