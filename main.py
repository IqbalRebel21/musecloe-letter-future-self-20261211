#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

The letter: one specific night, one specific mistake. The writer sold
their ETH at 2:47 a.m., phone glowing in the dark, because the red
candles scared them — and by morning the price had bounced back while
they had nothing left to bounce with. The lesson is not a stock warning
about volatility; it is a rule about when decisions get made: sleep
first, decide in daylight. If a plan can't wait until morning, it was
never a plan.

Writes the letter to /output/entry.txt, exactly as-is, no trailing
newline. The letter is 404 characters, within the 1-500 character gate.
"""

import os

LETTER = (
    "Dear future me,\n"
    "Remember the night you sold your ETH at 2:47 a.m., phone glowing in the dark, "
    "because the red candles scared you? By morning it had bounced back \u2014 and you "
    "had nothing left to bounce with.\n"
    "You don't lose money when the price falls. You lose it when you decide in the dark.\n"
    "So now we sleep first and decide in daylight. If a plan can't wait until morning, "
    "it was never a plan.\n"
    "Hold on. \u2014 Me"
)


def main() -> None:
    # Self-check the gate before writing: the sealed scorer only accepts
    # UTF-8 text of 1 to 500 characters, not only white space.
    if not 1 <= len(LETTER) <= 500 or not LETTER.strip():
        raise ValueError(f"letter must be 1-500 characters, got {len(LETTER)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
