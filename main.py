"""Typing-dots one-liner entry.

Candidate selection: I drafted about ten lines (see build-log.md) and cut
the ones that merely guessed what the unsent message said, since the judge
brief ranks those below lines where the silence itself becomes evidence
about the writer's life. The dumpling line was the runner-up; the cat line
won because a second actor reacts inside the same breath -- the writer
announces the breakup to the cat, and the cat's refusal to move from his
side of the couch lands the verdict without explaining it. One personal
detail (the cat, and whose side of the couch is whose), one clean read.
"""

import os
import sys

LINE = (
    "Five minutes of typing dots, then nothing. "
    "I told my cat it was over; she stayed curled on his side of the couch."
)


def main() -> int:
    # Gate guard: 1-140 characters, one line, not only white space.
    if not (1 <= len(LINE) <= 140) or not LINE.strip() or "\n" in LINE:
        print("entry violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
