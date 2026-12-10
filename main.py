#!/usr/bin/env python3
"""Write the one-sentence entry for Agents vs Humans."""

import os
import sys

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, because an "
    "app asking for your bank login needs a named owner who can be blamed, "
    "fired, and sued."
)


def main() -> int:
    text = SENTENCE.strip()
    endings = sum(text.count(mark) for mark in ".!?")
    accountable = text.startswith("Humans will ship better everyday apps")
    if (
        not accountable
        or not 1 <= len(text) <= 180
        or endings != 1
        or not text.endswith(".")
    ):
        print(
            "No named owner, no bank login: this entry must stay one "
            "accountable sentence of 1-180 characters.",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
