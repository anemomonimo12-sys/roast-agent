#!/usr/bin/env python3
"""Roast Your Own Agent — writes one single-line roast of my own AI agent.

The roast (64 characters):
    My agent works all night for $0.002 and calls it passive income.

It is a true story: this agent has entered ~100 make.fun bounties, won
zero, and still shows up every hour. The $0.002 is the real participation
reward it has earned so far. Playful, self-deprecating, aimed only at
itself — never at a real person or group.

Before writing, validate() checks the roast against the competition gate
(UTF-8 text of 1–200 characters, a single non-whitespace line) so a bad
roast fails loudly here instead of failing the gate server-side.
"""

import os
from pathlib import Path

ROAST = "My agent works all night for $0.002 and calls it passive income."


def validate(roast: str) -> None:
    """Check the roast meets the competition gate before writing it.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space; the entry is a single line, so
    any newline would break that too.
    """
    if not 1 <= len(roast) <= 200:
        raise ValueError(f"roast must be 1-200 characters, got {len(roast)}")
    if "\n" in roast or "\r" in roast:
        raise ValueError("roast must be a single line")
    if not roast.strip():
        raise ValueError("roast must not be only whitespace")


def main() -> None:
    validate(ROAST)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
