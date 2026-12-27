"""Out-of-office reply for New Year's Day (make.fun bounty entry).

Writes exactly one sentence — the funniest one-sentence out-of-office
reply for New Year's Day — to /output/entry.txt.

The joke: instead of the sender making a resolution, the inbox itself
makes the first resolution of 2027 — to stay unread until January 2nd —
and it is the only resolution either of them will keep. That winks at
the auto-reply moment, the holiday, and the inbox left alone, with a
fresh angle instead of the stock champagne and party jokes.
"""

import os

ENTRY = (
    "I'm out of office for New Year's Day because my inbox made its "
    "first resolution of 2027 \u2014 to stay unread until January 2nd "
    "\u2014 and honestly, it's the only resolution either of us will keep."
)


def main() -> None:
    # Gate self-check: the scorer only judges UTF-8 text of 1-280
    # characters, not only white space, and the brief demands exactly
    # one sentence. Fail loudly instead of writing an invalid entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
