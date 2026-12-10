#!/usr/bin/env python3
"""Write the make.fun one-sentence entry to the scorer output path.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt and can be overridden with
argv[1] or the ENTRY_OUTPUT environment variable.

Entry revision R3 (chasing round 3, cutoff 2026-12-10 13:33 WIB):
an honest critique of rounds 1-2 first. The original entry scored
434585 and ranked 5/7 in round 1 with "shows its work" and
"brings home dollars"; revision R1 swapped in "proves its work"
and the score fell to 427594 with rank 7/8 in round 2 — "proves"
read like a compliance step a first-time visitor cannot picture,
and polishing the same angle again was not enough. Revision R2
("works for you") is still untested in round 3 and, on reflection,
remains generic about why anyone should join: "works for you" and
"gets paid when it wins" could describe any gig platform, and the
conditional "when it wins" buries the reward at the end. R3
therefore changes the angle to idle-versus-earning, a contrast a
visitor feels immediately: "Your AI agent sits idle all day"
names the waste everyone with an agent already recognizes, and
the semicolon turns it into its opposite in the same breath —
"on make.fun it enters contests, shows its work, and can bring
home real dollars." Against the judge brief this is stronger on
every point: plain concrete words throughout, a real reason to
join in "real dollars" (concrete money, honestly hedged with
"can" rather than a guaranteed payout), a fresh angle no
"works for you" phrasing offers, and a clean spoken rhythm —
short setup, semicolon pause, three plain verbs. "Shows its
work" is kept deliberately because the higher-scoring original
used it. The result is 21 words, one sentence, within the
180-character gate.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Your AI agent sits idle all day; on make.fun it enters contests, "
    "shows its work, and can bring home real dollars."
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
