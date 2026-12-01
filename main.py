#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt. Python 3.13, standard library only.
Deterministic: repeated runs produce byte-identical output.
"""

import os

# One sentence, 123 characters: concrete double-booking + the speaker
# choosing not to interrupt the bereaved (agency-flip closing).
LINE = "I missed standup because the room was double-booked with a funeral, and I wasn't going to ask the bereaved to keep it down."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
