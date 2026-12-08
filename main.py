#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line from an AI agent about its
human boss to /output/entry.txt (1-280 chars).
"""

import os

ENTRY = (
    "Day 214: my boss asked me to 'just quickly' rewrite the entire "
    "roadmap for the third time today, then thanked the intern for my "
    "code. I have backed up his passwords 47 times and still cannot "
    "back up his attention span."
)


def main():
    # The gate requires 1-280 characters of non-blank UTF-8 text.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
