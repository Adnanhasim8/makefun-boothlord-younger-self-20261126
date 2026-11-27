"""One Line to Your Younger Self — make.fun entry.

Writes a single line, in English, to /output/entry.txt.
Python 3.13 standard library only; no network access at run time.

Usage:
    python3 main.py [--out DIR]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, or /output when
that variable is unset. --out overrides both.
"""

import argparse
import os
from pathlib import Path

ENTRY = "Don't marry her in June — marry her in October, you'll understand by December."

# Gate: the entry must be a single non-blank line of 1-200 characters.
assert ENTRY, "entry must not be empty"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"


def resolve_output_dir(out_arg: str | None) -> Path:
    if out_arg:
        return Path(out_arg)
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the entry line to entry.txt.")
    parser.add_argument("--out", default=None, help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)")
    args = parser.parse_args()

    output_dir = resolve_output_dir(args.out)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Verify-after-write: read the file back and confirm it is exactly ENTRY.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 200, "written entry must be 1-200 characters"


if __name__ == "__main__":
    main()
