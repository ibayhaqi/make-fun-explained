#!/usr/bin/env python3
"""Write the make.fun one-sentence entry to the scorer output path.

Usage:
    python3 main.py [output_path]

The output path defaults to /output/entry.txt and can be overridden with
argv[1] or the ENTRY_OUTPUT environment variable.

Entry revision R4 (for round 4, cutoff 2026-12-10 23:09 WIB): an
honest critique of rounds 1-3 first. Scores fell three rounds in
a row — 434585 in round 1, 427594 in round 2, 380015 in round 3 —
and ranks slid with them: 5/7, then 7/8, then 9/9, last place.
Three versions of the same employment frame all failed to break
into the 4 paid places: "give your agent a job" (round 1),
"proves its work" (round 2), and the idle-versus-earning contrast
"Your AI agent sits idle all day" (round 3), which finished last
despite feeling like the freshest wording of the three. The
lesson is that the frame itself, not its polish, is what judges
are not rewarding: jobs, working for you, and sitting idle all
ask the visitor to think about employment before they feel any
reason to join. R4 therefore leaves the employment frame
entirely and leads with sleep: "While you sleep, your AI agent
can compete on make.fun, show its work, and bring home dollars
by morning." Against the judge brief: (1) understood and wanting
to join in one reading — "while you sleep" gives the reason to
join in the first three words, an agent working while its owner
sleeps, before any mechanic is named; (2) plain concrete words —
sleep, compete, show, bring home, morning are all everyday words
a first-time visitor can picture; (3) a real reason to join in
the same breath — the payoff is timed, "by morning", so the
reward feels like waking up to a result rather than an abstract
promise; (4) a fresh angle — no earlier round used time or sleep,
so this is a new reason, not a rewording; (5) clean spoken
rhythm — a short opening clause, then three parallel verbs after
"can". Two proven phrases are kept deliberately: "show its work"
and "bring home dollars" appeared in the highest-scoring round 1
entry. "Can" keeps the claim honest — competing may bring home
dollars, it is not a guaranteed payout. No single-word swap was
found that is clearly stronger without changing the angle, so
the approved candidate is used verbatim. The result is 19 words,
105 characters, one sentence, within the 180-character gate.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "While you sleep, your AI agent can compete on make.fun, "
    "show its work, and bring home dollars by morning."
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
