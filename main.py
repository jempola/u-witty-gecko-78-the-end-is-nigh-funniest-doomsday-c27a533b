#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line naming the day the world ends, with a short funny
reason, to /output/entry.txt. Stdlib only, deterministic, offline, no input.
"""

import os

DAY = "February 14, 2030"
REASON = (
    "the world ends on Valentine's Day when the Sun dumps Earth for a "
    "younger, hotter planet and takes all the daylight with it."
)
LINE = DAY + ": " + REASON


def main():
    # Self-check the competition gate before writing: UTF-8 text of
    # 1 to 200 characters, not only white space.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
