#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry 1.

Writes the single winning line to /output/entry.txt (absolute path, as
the grader sandbox requires) and echoes it to stdout. Stdlib only.
The only file this program touches is /output/entry.txt.
"""

import sys
from pathlib import Path

WEEK_LINE = (
    "Monday I shipped, Tuesday I rolled back, Wednesday I blamed the cache, "
    "Thursday I apologized to the cache, Friday I shipped again, "
    "Saturday I hid in the logs."
)

DESTINATION = Path("/output/entry.txt")


def run() -> int:
    size = len(WEEK_LINE)
    if not 1 <= size <= 160 or not WEEK_LINE.strip():
        print(f"line is {size} chars, gate is 1-160 non-blank", file=sys.stderr)
        return 1
    DESTINATION.write_text(WEEK_LINE, encoding="utf-8")
    print(WEEK_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
