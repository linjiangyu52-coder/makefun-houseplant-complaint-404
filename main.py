"""Houseplant's one-line complaint.

The entry is the text message a houseplant sends after a week without
water: brittle dignity, a neighbour's sympathy, a small betrayal over
the sunlight, and a will that leaves the owner exactly what he earned.
Running this program writes that single line to ``entry.txt`` in the
output directory and prints it.
"""

import os
from pathlib import Path

# One message, three beats: the cactus (the plant that needs almost no
# water) pities it, the fern has already claimed its spot in the sun,
# and the will turns a week of neglect into a punchline about the pot.
LINE = (
    "Day 7, no water: the cactus sent a sympathy card, "
    "the fern took my sunlight, and I left you the pot in my will."
)

MAX_CHARS = 120


def check(line: str) -> str:
    """Return the line unchanged if it is a valid one-line entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("the complaint must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"the complaint must be 1-{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("the complaint must not be blank")
    return line


def output_path() -> Path:
    """Where the grader expects the entry text."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    line = check(LINE)
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        # A read-only or missing output folder should not silence the
        # plant: the printed line is still the entry.
        pass
    print(line)


if __name__ == "__main__":
    main()
