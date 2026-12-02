#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line sales pitch entry.

Writes the entry text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Your dermatologist died 300 years ago. SPF 100 is the replacement: "
    "one coat at dawn, one at noon, and the sun goes from death sentence "
    "to background lighting."
)


def verify() -> int:
    text = ENTRY
    n = len(text)
    ok = 1 <= n <= 199 and text.strip() != ""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        ok = False
    print(f"verify {'ok' if ok else 'FAIL'}: {n} chars, UTF-8, within gate 1-199")
    return 0 if ok else 1


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
