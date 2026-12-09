#!/usr/bin/env python3
"""Write a one-line SOL price call for tomorrow to /output/entry.txt."""

import os

ENTRY = (
    "SOL closes tomorrow at $66.40: trapped shorts must cover into thin asks "
    "as steady spot-ETF buying removes the supply that capped $63 today."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, over the 160 limit"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
