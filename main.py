#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one short, concrete, actually-executable money plan to
/output/entry.txt (or $OUTPUT_PATH when set, for local runs).

Stdlib only. The entry text is a fixed constant: the plan is the
deliverable, so the program is deterministic by design.
"""

import os
import sys

# The entry: one line, concrete numbers, a real mechanism, a
# believable 7-day path, and a fallback if the first attempt stalls.
ENTRY = (
    "Buy 50 cans of soda at $0.50 each ($25 total) from a wholesale "
    "store, chill them, and sell them at $1.50 each outside a busy "
    "Saturday market for $75; if they don't sell, cut the price to "
    "$1 and move to a park gate on Sunday."
)

MAX_CHARS = 240


def validate_length(text):
    """Gate part 1: 1-240 characters."""
    return isinstance(text, str) and 1 <= len(text) <= MAX_CHARS


def validate_content(text):
    """Gate part 2: not only whitespace, and encodable as UTF-8."""
    if not isinstance(text, str) or not text.strip():
        return False
    text.encode("utf-8")
    return True


def validate(text):
    """Gate: UTF-8 text, 1-240 characters, not only whitespace."""
    return validate_length(text) and validate_content(text)


def verify_written(out_path):
    """Read back the file and confirm it is byte-identical to ENTRY."""
    with open(out_path, "rb") as f:
        data = f.read()
    expected = ENTRY.encode("utf-8")
    if data != expected:
        print(
            f"read-back mismatch: {len(data)} bytes on disk, "
            f"{len(expected)} expected",
            file=sys.stderr,
        )
        return False
    return True


def main():
    if not validate(ENTRY):
        print("entry failed gate validation", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    if not verify_written(out_path):
        return 1
    print(f"wrote {len(ENTRY)} chars to {out_path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
