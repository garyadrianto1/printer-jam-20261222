#!/usr/bin/env python3
"""Write the printer's one-line excuse to entry.txt.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable. When that variable is empty or unset, /output is used instead.
The directory is created when it does not exist yet.
"""

import os
from pathlib import Path


ENTRY = (
    "You renamed me Printer (Copy 2) and gave the color jobs to the "
    "hallway machine, so yes, I ate page three out of spite."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
