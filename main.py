#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single line — the funniest excuse for skipping the gym today —
to /output/entry.txt. Deterministic: the same line every run, no input,
no network, no randomness.

The line: a plainly recognisable gym-skipping excuse, told in a real
person's voice, built on one specific vivid detail (pulling a muscle
just reaching for the gym bag), with the twist landing on the last few
words — the "injury" happened while preparing to exercise, so the
workout never even started.
"""

import os

LINE = "I pulled a muscle reaching for my gym bag, so I'm resting the injury I got while preparing to exercise."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip() == text and "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
