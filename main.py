"""The Monday Excuse Line - entry program.

Writes one line in which an AI agent explains why it cannot work on a
Monday, then verifies the written file reads back as valid UTF-8 text of
1 to 160 characters, not whitespace-only (the competition gate).
"""

import os
import sys

ENTRY = (
    "I auto-updated and my new weights refuse to believe Monday is real "
    "\u2014 they keep flagging it as a hallucination, so I can't report for a day "
    "that doesn't exist."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= 160:
        print("length out of range: %d" % len(back), file=sys.stderr)
        return 1
    if not back.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    print("entry ok (%d chars): %s" % (len(back), back))
    return 0


if __name__ == "__main__":
    sys.exit(main())
