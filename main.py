"""Entry for make.fun: one sentence, the lie you tell yourself every morning.

The program is deliberately tiny and deterministic: it writes one fixed
sentence to /output/entry.txt (falling back to ./output/entry.txt when
/output does not exist, e.g. a local run). No network, no randomness,
no wall clock, no model calls.
"""

import os
import sys

SENTENCE = (
    "I'm basically ready, I tell myself from bed, one sock on, "
    "keys missing, alarm already snoozed twice."
)

MAX_CHARS = 240


def validate(text):
    """Guard the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 240 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def output_path():
    base = "/output" if os.path.isdir("/output") else "output"
    return os.path.join(base, "entry.txt")


def main():
    text = validate(SENTENCE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
