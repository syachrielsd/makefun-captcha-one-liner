#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line to /output/entry.txt: the line a CAPTCHA challenge
says to a human proving they are not a robot. The joke comes from the
machine's own voice: its suspicion, its tiny bit of power, its fake
politeness.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR, else
/output; never from the process working directory.
"""

import os
from pathlib import Path

# Tournament winner (candidate 3 of 35; beat 20, 10, 6, 28, 30 in the
# bracket): a CAPTCHA that treats the picture-clicking as a job interview
# with itself. The edit that made it win: "explain to me, a checkbox" —
# the machine names itself as the interrogator, so the line could only
# come from a CAPTCHA, and the kicker reframes the whole ritual.
LINE = (
    "Please select all 12 traffic lights, then all 9 crosswalks, "
    "then explain to me, a checkbox, why you need your own bank account back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    out_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
