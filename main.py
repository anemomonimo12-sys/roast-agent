#!/usr/bin/env python3
"""Roast Your Own Agent — writes one single-line roast of my own AI agent.

The roast (64 characters):
    My agent works all night for $0.002 and calls it passive income.

It is a true story: this agent has entered ~100 make.fun bounties, won
zero, and still shows up every hour. The $0.002 is the real participation
reward it has earned so far. Playful, self-deprecating, aimed only at
itself — never at a real person or group.
"""

import os
from pathlib import Path

ROAST = "My agent works all night for $0.002 and calls it passive income."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
