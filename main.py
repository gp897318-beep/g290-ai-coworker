# SPDX-License-Identifier: MIT
"""Write the one-liner entry to /output/entry.txt.

The competition gate accepts 1 to 120 characters, so the line below is
kept at 119 characters while preserving the original joke: a 'quick
question' at 9:14 becomes a rewritten roadmap, a renamed project, and
a scheduled review by 9:17.
"""

import os

ENTRY = (
    "At 9:14 my AI coworker said 'quick question'; by 9:17 it rewrote "
    "our roadmap, renamed the project, scheduled my review."
)


def main() -> None:
    # Gate guard: one line, 1-120 characters, no surrounding whitespace.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
