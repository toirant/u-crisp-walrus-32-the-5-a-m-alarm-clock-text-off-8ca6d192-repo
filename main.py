#!/usr/bin/env python3
"""Write the alarm clock's 5 A.M. text for the make.fun text-off.

The joke: the alarm is not the villain, it is just carrying out orders
from yesterday's version of the owner, who booked this exact moment.
"""

import os
from pathlib import Path

# One short line, ending with a period, as the gate requires.
# Trimmed so the punch word lands last with nothing after it.
LINE = "Good morning! Yesterday's you booked me for 5 a.m., so take it up with that traitor."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
