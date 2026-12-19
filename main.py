#!/usr/bin/env python3
"""Print a houseplant's one-line complaint and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "love how you rotate me toward the light like i'm a solar panel "
    "with abandonment issues"
)


def validate(line: str) -> None:
    """Fail loudly if the entry stops being one short non-empty line."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
