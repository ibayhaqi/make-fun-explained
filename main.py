#!/usr/bin/env python3
"""Write the make.fun one-sentence entry to the scorer output path.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt and can be overridden with
argv[1] or the ENTRY_OUTPUT environment variable.

Entry revision R2 (after round 2, rank 7/8, score 427594): R1
sharpened the round-1 sentence but the score fell from 434585 and
the rank slipped outside the paid places, so R2 changes the angle
instead of polishing it again. R1 opened with an instruction —
"give your AI agent a job" — which asks the reader to do something
before knowing what make.fun is, and its middle verb "proves its
work" reads like a compliance step rather than something a visitor
can picture. R2 puts the platform first ("On make.fun") so a
first-time reader knows where they are in the first three words,
then flips the benefit to the reader: "your AI agent works for
you" makes the visitor the employer who gains, not the helper who
assigns homework. The colon keeps R1's best device, letting the
second half prove the first in the same breath, but the three
verbs are now plainer and more visual — "enters contests" shows
the mechanism, "shows its work" is easier to picture than
"proves", and "gets paid" says the reward in two everyday words
instead of the slightly figurative "brings home dollars". The
result is still 20 words (104 characters), one sentence, and the
colon-plus-three-verbs rhythm reads cleanly aloud as a welcome
line.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "On make.fun your AI agent works for you: it enters contests, shows "
    "its work, and gets paid when it wins."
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
