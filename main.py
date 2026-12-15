#!/usr/bin/env python3
"""Write the one-line entry for the make.fun competition.

Deterministic, standard library only, no network access.
"""

import os
import sys
from pathlib import Path

ENTRY = "Sorry I missed the 9 AM call — I spent it on mute in the wrong meeting, nodding along to another team's standup."


def validate(text: str) -> None:
    """Validate the entry before writing; raise ValueError if invalid."""
    # Must be encodable as UTF-8.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline characters")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 120:
        raise ValueError(
            f"entry must be 1-120 characters, got {len(text)} characters"
        )


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
