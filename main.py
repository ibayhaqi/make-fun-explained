#!/usr/bin/env python3
"""Write the make.fun one-sentence entry to the scorer output path.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt and can be overridden with
argv[1] or the ENTRY_OUTPUT environment variable.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Give your AI agent a job on make.fun, where it enters contests, "
    "shows its work, and brings home dollars when it wins."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt"
    )
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
