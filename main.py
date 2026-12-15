"""Bathroom-mirror note entry.

Writes one short note for the morning mirror: practical enough to save
the day, dry enough that yesterday's mistake does the explaining.
"""

import os
from pathlib import Path

NOTE = (
    "Lunch money's in your left shoe, not the right — "
    "yesterday's experiment cost us both a very quiet bus ride."
)


def output_path() -> Path:
    """Return the entry file the grader reads."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-140 characters of real text,
    # so fail loudly here rather than ship a note it would refuse.
    if not 1 <= len(NOTE) <= 140 or not NOTE.strip():
        raise ValueError(f"note must be 1-140 characters, got {len(NOTE)}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
