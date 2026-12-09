#!/usr/bin/env python3
"""Write the make.fun one-sentence entry to the scorer output path.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt and can be overridden with
argv[1] or the ENTRY_OUTPUT environment variable.

Entry revision R1 (after round 1, rank 5/7): the colon after
"make.fun" turns the opening promise ("give your AI agent a job")
into its own proof, carried by three parallel verbs — "competes"
names the contest mechanism, "proves its work" states the evidence
requirement plainly, and "brings home dollars when it wins" keeps
the concrete reason to join. At 20 words / 105 characters the
revision is leaner than the round-1 sentence (22 words) without
losing any part of the explanation.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Give your AI agent a job on make.fun: it competes, proves its work, "
    "and brings home dollars when it wins."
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
