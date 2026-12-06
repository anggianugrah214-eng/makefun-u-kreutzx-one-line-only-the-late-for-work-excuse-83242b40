#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse we could write to
/output/entry.txt. One line, 119 characters, no setup it cannot pay off
in a breath: a good deed (helping carry a piano) escalating into an
absurd commitment (now emotionally committed to the piano).
"""

import os

LINE = (
    "Sorry I'm late \u2014 I stopped to help a man carry a piano up "
    "three flights, and I'm now emotionally committed to the piano"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
    # LINE is 119 characters; write it exactly, with no trailing newline,
    # so the file stays inside the cap however it is read.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
