#!/usr/bin/env python3
"""Write the expired-session notice, funny and painful, to /output/entry.txt.

Standard library only, deterministic, no network. The program holds one
line, checks it fits the 1-199 character gate, and writes it out.
"""

import os

LINE = (
    "Your session has expired, so everything you just typed is now "
    "officially a memory. Log in again to lose it all over again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise ValueError(
            f"entry must be 1-199 characters, got {len(text)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
