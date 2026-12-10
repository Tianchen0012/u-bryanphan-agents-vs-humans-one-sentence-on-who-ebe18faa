#!/usr/bin/env python3
"""Write one sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why.

Deterministic: the sentence is a fixed literal, so every run writes
byte-identical output. Stdlib only, no network, no reads outside the repo.
"""

import os

# The sentence is 172 chars: inside the 1-180 gate, one side taken, one reason given.
SENTENCE = (
    "AI agents will ship better everyday apps by the end of 2027 "
    "because they test a hundred versions against users overnight, "
    "while a human team bets its quarter on one design."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Enforce the gate locally: one sentence, 1-180 chars, one line.
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    assert SENTENCE.count("\n") == 0
    assert SENTENCE.strip() == SENTENCE
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
