#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single growth idea (one sentence) to /output/entry.txt.

The idea: turn daily check-in streaks into badge upgrades. Checking in
7 days in a row mints a Bronze Streak badge, keeping the streak alive
upgrades it to Silver at 30 days and Gold at 90 days, so each daily
check-in visibly earns the next badge — more check-ins and more mints
from the same loop.
"""

import os

SENTENCE = (
    "Turn check-in streaks into badge upgrades: check in 7 days in a row "
    "to mint a Bronze Streak badge, keep the streak alive to upgrade it to "
    "Silver at 30 days and Gold at 90 days, so each daily check-in visibly "
    "earns the next badge."
)


def main() -> None:
    # Gate in competition.yaml: UTF-8, 1-240 characters, not only whitespace,
    # exactly one sentence.
    assert 1 <= len(SENTENCE) <= 240, f"entry is {len(SENTENCE)} characters"
    assert SENTENCE.strip(), "entry must not be only whitespace"
    assert "\n" not in SENTENCE, "entry must be a single line"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
