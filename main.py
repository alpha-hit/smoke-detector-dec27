"""Smoke Detector Restaurant Review — one line, <=180 characters.

Brief: a restaurant review of a burnt dinner written by the kitchen
smoke detector that watched it happen; scathing, fast laugh,
recognisable kitchen image; judged pairwise.

Candidates drafted in-session (WIN METHOD):
1. (170 chars) "I gave the chicken a nine-minute, 85-decibel standing
   ovation from the ceiling — black outside, raw inside — and the
   chef bowed, called it ambience, and served it anyway."
2. (142 chars) "Table 4 steak reached cremation before medium; I filed
   my review at full volume from the ceiling, and the waiter fanned
   me with the wine list."
3. (159 chars) "I screamed for nine minutes straight and the chef
   still plated the charcoal chicken, so either I am the smoke
   detector or this kitchen's only honest food critic."

Choice: #1. The alarm reframed as a standing ovation is the freshest
twist (not the stock "five stars / would not recommend"), and it is
pinned to the narrator with concrete numbers — nine minutes,
85 decibels, from the ceiling. "Black outside, raw inside" is the
scathing food-critic verdict in four words, and the chef bowing,
calling it ambience and serving it anyway lands a second laugh on a
recognisable kitchen image. #2's cremation line is tight but the
waiter-fanning gag is well-worn; #3 spends its twist explaining the
premise instead of reviewing the food.
"""

import os

LINE = (
    "I gave the chicken a nine-minute, 85-decibel standing ovation "
    "from the ceiling — black outside, raw inside — and the chef "
    "bowed, called it ambience, and served it anyway."
)


def write_entry(line: str) -> str:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= 180, "entry must be at most 180 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return "entry.txt"


def main() -> None:
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
