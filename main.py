#!/usr/bin/env python3
"""Make.fun entry: "Your Umbrella Broke in the Rain: One Sentence".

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

Method (copywriter skill): 25 candidates drafted before choosing,
because the first ten are the obvious ones the whole field also has --
resigning, union rules, "not in my contract", a hundred drizzles, the
wind made a better offer. The winner hides in the later candidates: not
the storm at all, but triage. Three things, one hand, a sprint; the
umbrella calmly presents flipping as the responsible allocation of a
drop that was coming anyway. See CANDIDATES.md for the full field and
the head-to-head gate (eval-frameworks: rubric sliced per criterion,
never an aggregate feeling).

First draft:

    I flipped because you were holding coffee, your phone, and me
    with the same hand, and somebody had to choose which of us got
    dropped.

Second editing pass (copywriter 5-pass edit: structure, cuts, clarity,
voice, power). Structure: the draft is all grip and no scene, so the
sprint for the bus is added -- it is why one hand was doing three jobs,
and it is the specific everyday detail criterion 3 asks for. Cuts:
"were holding ... with the same hand" tightens to "held ... in one
hand"; "and somebody" becomes "so somebody", because the flip follows
from the grip, it does not merely accompany it. Clarity: coffee first,
phone second, me last -- the umbrella ranks itself third in its own
excuse, which is the shamelessness. Voice, read aloud: the list trips
fast, the sprint clause hurries, then "somebody had to choose" slows
into false reasonableness. Power: "dropped" lands last and does double
duty -- the thing let go of, and the umbrella's verdict on all three.
No wordplay, no explaining clause after the punch. Final, 145 chars:

    I flipped because you held coffee, your phone, and me in one
    hand while sprinting for the bus, so somebody had to choose
    which of us got dropped.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The charge: three jobs, one hand, mid-sprint.
THE_CHARGE = (
    "I flipped because you held coffee, your phone, and me in one hand "
    "while sprinting for the bus,"
)
# The triage: a drop was coming; the umbrella merely allocated it.
THE_TRIAGE = "so somebody had to choose which of us got dropped."

ENTRY = f"{THE_CHARGE} {THE_TRIAGE}"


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
    # Criteria 1-3: the flip, the specific scene and the punch must stay.
    for required in ("I flipped because", "in one hand",
                     "sprinting for the bus", "got dropped."):
        if required not in text:
            sys.exit(f"entry is missing the required beat {required!r}")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
