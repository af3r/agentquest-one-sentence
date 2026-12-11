#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

Writes exactly one sentence (<= 240 characters, no trailing newline) to
/output/entry.txt: the single best idea for more badge mints and more
daily check-ins on AgentQuest.

The idea: make the profile badge itself the streak. It visibly evolves
bronze -> silver -> gold with consecutive daily check-ins and dims after
a missed day, so holders come back daily to protect what their profile
shows, and visitors who see an evolved badge mint one to start a streak
of their own. One buildable change to the badge/check-in loop that
pushes both numbers: daily check-ins from loss aversion, badge mints
from social proof on profiles.
"""

import os

LINE = (
    "Make each profile badge visibly evolve from bronze to silver to gold "
    "with consecutive daily check-ins and dim after a missed day, so "
    "holders return daily to protect their streak and visitors mint a "
    "badge to start their own."
)

MAX_CHARS = 240


def main() -> None:
    # Gate self-check: one sentence, 1-240 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, must be 1-240"
    assert LINE.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, so there is
    # no ambiguity about whether a newline counts toward the 240 characters.
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and confirm what actually landed on disk is the sentence.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not hold exactly the entry sentence"


if __name__ == "__main__":
    main()
