#!/usr/bin/env python3
"""Write the entry for the make.fun bounty "The Microwave's Best Excuse"
($2, https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488), by @piratedyan-02.

The entry is fixed and deterministic: the program writes the same bytes
on every run. Constraint: one line, at most 280 characters.
"""

import os
from pathlib import Path

ENTRY = "I spun your plate for three minutes straight — if the soup stayed cold, that's on the soup. I did my laps, I kept the light on, I even beeped twice."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
