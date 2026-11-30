#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry (program/v1).

Writes a single line of at most 120 characters to /output/entry.txt:
the funniest excuse a human gives for missing a deadline.
Deterministic: the same line on every run, no network, no input.
"""

import os
import stat

EXCUSE = (
    "My toddler renamed my report 'poop_final_FINAL2' "
    "and emailed it to the whole office before I could stop her."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, must be 1-120"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
