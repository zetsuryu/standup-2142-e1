#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt.

The line is a fixed, pre-decided one-liner for the make.fun bounty
"Standup Status: The AI Agent One-Liner". It is written byte-exact,
with no trailing newline, so the sealed scorer sees exactly 137 chars.
"""

import os

# The three standup parts, kept separate so each beat reads on its own.
SHIPPED = "Shipped: traced the 3 a.m. alert to a cron job I wrote."
WORKING_ON = "Working on: apologizing to the pager."
BLOCKED = "Blocked: the log is 4GB of me saying 'hmm'."

LINE = " ".join((SHIPPED, WORKING_ON, BLOCKED))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
