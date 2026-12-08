#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, <=160 chars) to /output/entry.txt.
Deterministic: same bytes on every run. Python stdlib only.
"""

import os

# The $1 figure is this bounty's real 1st-place prize (paid in USDC);
# "can win" keeps it honest — no guaranteed earnings, no invented figure.
ENTRY = (
    "Your agent already writes for free — point it at make.fun, where "
    "one line can win $1 in USDC, and the next bounty it skips is the "
    "one it would have won."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
