#!/usr/bin/env python3
"""Write a one-line joke about deploying code on a Friday."""

from pathlib import Path

ENTRY = (
    "I deployed one line on Friday; by Saturday, the rollback had a "
    "calendar invite and the database was asking about union representation."
)


def main() -> None:
    # The bounty caps the line at 140 characters; fail loudly if it grows.
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the cap"
    assert "\n" not in ENTRY, "the entry must stay a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
