#!/usr/bin/env python3
"""Write one single-line joke about robots quietly taking over everyday life."""
import os
import sys

ENTRY = "My smart speaker learned my voice in a day and secrets in a week; yesterday it answered my mum first \u2014 in my voice, promising I\u2019ll visit every Sunday."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = ENTRY
    if not (1 <= len(text) <= 240) or "\n" in text or not text.strip():
        print(
            f"entry fails the 1-240 char one-line gate "
            f"(got {len(text)} chars, newline={chr(10) in text})",
            file=sys.stderr,
        )
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
