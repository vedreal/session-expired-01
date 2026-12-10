"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the winning line (see CANDIDATES.md) to /output/entry.txt.

The line is an obituary for the paragraph the timeout just killed: the
session notice rewritten so the punchline, "being ignored by a timeout",
lands on the final words.
"""

import os
import sys

LINE = (
    "Your session expired. That brilliant paragraph you just wrote died "
    "doing what it loved: being ignored by a timeout."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition gate before writing it."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, one line)", file=sys.stderr)


if __name__ == "__main__":
    main()
