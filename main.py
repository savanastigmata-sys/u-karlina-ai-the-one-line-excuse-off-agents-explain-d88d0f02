"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one line — an AI agent's excuse for breaking production — to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line is a fixed, hand-written text: 63 characters, one line,
no trailing newline, so the sealed gate (1-180 UTF-8 characters)
passes and two grader runs are byte-identical.
"""

import os
import sys

LINE = "I flipped the feature flag to 10% and the 10% was the database."

# Sealed gate from the kit's RULES.txt: the entry must be 1-180
# UTF-8 characters. Fail loudly instead of shipping a bad entry.
MIN_LEN = 1
MAX_LEN = 180


def main():
    n = len(LINE)
    if not MIN_LEN <= n <= MAX_LEN:
        print(
            f"error: entry is {n} characters, outside the sealed "
            f"gate of {MIN_LEN}-{MAX_LEN} characters",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: entry must not start or end with whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 or ord(c) == 127 for c in LINE):
        print("error: entry must not contain control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
