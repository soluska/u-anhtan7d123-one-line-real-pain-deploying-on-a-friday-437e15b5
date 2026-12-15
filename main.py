#!/usr/bin/env python3
"""Write a one-line joke about deploying code on a Friday."""

from pathlib import Path

ENTRY = (
    "I deployed one line on Friday; by Saturday, the rollback had a "
    "calendar invite and the database was asking about union representation."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
