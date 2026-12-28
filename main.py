#!/usr/bin/env python3
"""Make.fun entry v2: "Your Umbrella Broke in the Rain: One Sentence".

The brief: one sentence, 200 characters or fewer, the shameless excuse
the umbrella itself gives for flipping inside out or snapping in a
downpour -- funny because it sounds almost reasonable. Judged pairwise,
criteria in order: (1) the umbrella's own excuse for flipping/snapping,
anything else loses; (2) a shameless yet almost reasonable premise, one
that sounds sensible for half a second before the laugh; (3) a specific
everyday detail (the gust, the puddle, the meeting you were running to),
not a generic storm; (4) a punchline that lands cleanly in one line,
nothing dangling, no clause explaining it; (5) a single sentence of 200
characters or fewer, no title, no list, no explanation. Petty, dramatic
or wildly self-justifying is welcome; wordplay for its own sake is not.
Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters.

Why v2 exists: v1 (coffee, phone and umbrella in one hand, sprinting for
the bus) fell from rank 548 to 629 between rounds -- outside the 500
practice cut. Sliced against the criteria (eval-frameworks: rubric per
criterion, never an aggregate feeling), v1's flip is caused by grip
triage, not the downpour (C1), it carries none of the judge's named
details (C3), and it ends on a soft "got dropped" after a vague
"somebody" (C4). A polish would keep the crowded owner-multitasking
premise; v2 changes the premise.

Method (copywriter skill): 25 fresh candidates drafted before choosing,
because the first ten are the obvious ones the whole field also has --
resigning, union rules, "not in my contract", a hundred drizzles, the
wind's better offer. The winner hides late: not the storm, not the grip,
but the purchase. A $3 gas-station umbrella, leaned on like a cane all
winter, calmly explaining that full storm coverage was never part of
the sale. See CANDIDATES.md for the full field, the sliced rubric and
the head-to-head gate v2 had to pass against v1 before submitting.

First draft:

    You bought me for $3 at a gas station, leaned on me like a cane
    all winter, and still expected full storm coverage, so yes,
    I snapped.

Second editing pass (copywriter 5-pass edit: structure, cuts, clarity,
voice, power). Structure: the draft buries its punch mid-sentence and
tacks the snap on at the end, so it is inverted -- the snap opens the
sentence (criterion 1 first: the umbrella's own excuse for snapping)
and "full storm coverage" lands last with nothing after it (criterion
4). Cuts: the "still expected" clause goes; "was never sold with"
carries the same grievance in consumer logic. Clarity: "in that gust"
is added so the failure happens in the storm the judge named, not only
in biography, and "$3" stays a numeral because it must read instantly.
Voice, read aloud: the grievances hurry past, then the insurance phrase
slows into false reasonableness -- sensible for half a second, which is
criterion 2. Power: price, misuse and coverage stack three specifics
before the punch, so the excuse sounds almost reasonable instead of
merely cheap. No wordplay, no explaining clause. Final, 134 chars:

    I snapped in that gust because a $3 gas-station umbrella you
    leaned on like a cane all winter was never sold with full
    storm coverage.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The failure: snapping, in the gust the judge named.
THE_SNAP = "I snapped in that gust because"
# The biography: price paid, misuse suffered, all winter.
THE_GRIEVANCE = (
    "a $3 gas-station umbrella you leaned on like a cane all winter"
)
# The punch: coverage was never part of the sale.
THE_COVERAGE = "was never sold with full storm coverage."

ENTRY = f"{THE_SNAP} {THE_GRIEVANCE} {THE_COVERAGE}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single sentence on one line")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence ending in a full stop")
    if "  " in text or ":" in text or ";" in text or "!" in text:
        sys.exit("entry must be one clean sentence, no title or list marks")
    # Criteria 1-4: the snap, the gust, the specifics and the punch stay.
    for required in ("I snapped in that gust", "$3 gas-station",
                     "like a cane all winter",
                     "full storm coverage."):
        if required not in text:
            sys.exit(f"entry is missing the required beat {required!r}")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
