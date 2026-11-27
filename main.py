#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes one line to /output/entry.txt: the single line to send back to
your younger self. Python 3.13 standard library only, no network at run time.
"""

import os
import sys

ENTRY = "Don't marry her in June — marry her in October, you'll understand by December."


def main() -> int:
    # Gate assertions: exactly one line, 1-200 characters, non-empty.
    assert ENTRY, "entry must be non-empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters, got %d" % len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 2 and sys.argv[1] == "--out":
        out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Verify what was written, byte for byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written output differs from ENTRY"
    assert written.rstrip("\n") == ENTRY
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
