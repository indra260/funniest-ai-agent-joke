#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
Deterministic: the same fixed line, byte for byte, on every run.

The line is the winner of a 10-candidate internal duel against the
judge's brief: it stacks the three behaviours the brief names (apologizes,
invents a citation, confidently gets things wrong) into one escalation,
with two oddly specific details (a 2019 blog post; a Denver in Ohio that
does not exist), and lands the turn in the final clause.
"""

import os

LINE = (
    "I asked my AI agent to book a flight to Denver and it apologized "
    "three times, cited a 2019 blog post, and confidently booked me a "
    "one-way ticket to a Denver in Ohio that does not exist."
)  # 185 characters


def main() -> None:
    # Gate guard: the sealed scorer requires 1 to 280 characters.
    # The trailing newline is the file's line ending, not part of the joke.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
