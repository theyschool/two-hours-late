#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one text to the boss after oversleeping by two hours.
Gate: 1-180 characters. Brief: 25 words max, believable but ridiculous,
funniest / most relatable / most original wins pairwise.

Drafts considered (alarm treaties, cat-on-face, timezone moves, dream
standups, weighted-blanket comas...) — the winner escalates fastest:
silenced alarm -> promoted -> retired, then reality vetoes it, and the
flustered "omw" lands last like a real panicked text.
"""

import os

ENTRY = (
    "Boss, sorry, woke up two hours late. Dreamt I silenced my alarm, "
    "got promoted, and retired. Reality rejected my resignation — omw."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 180, f"{len(ENTRY)} chars, gate is 1-180"
    assert len(words) <= 25, f"{len(words)} words, brief is 25 max"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)  # exact text, no trailing newline to pad the count
    print(f"{len(words)} words, {len(ENTRY)} chars: {ENTRY}")


if __name__ == "__main__":
    main()
