#!/usr/bin/env python3
"""Place the competition entry line into entry.txt.

The story lives in one constant below. This script does nothing else:
it resolves the output directory from MAKEFUN_OUTPUT_DIR (falling back
to /output), creates it if needed, and writes the line there as UTF-8.
"""

import os
import sys

STORY = "For nine years Eli typed 'I'm sorry' to his father every Christmas Eve and deleted it; this year he pressed send and set the phone beside the urn."


def resolve_out_dir() -> str:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def main() -> int:
    line = STORY.strip()
    if not 1 <= len(line) <= 240:
        print(f"entry length {len(line)} is outside 1-240 characters", file=sys.stderr)
        return 1
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(STORY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
