#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to the world to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line must be valid under the competition gate: UTF-8 text of
1 to 280 characters, a single line, and not only whitespace.
"""

import os
import sys

ENTRY = (
    "Wake up above the clouds on Mount Bromo as the sun spills gold over "
    "the crater, swim a turquoise Raja Ampat reef by noon, and end the day "
    "eating smoky rendang beside strangers who insist you are family — "
    "Indonesia doesn't ask you to visit, it dares you not to."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Raise ValueError unless the entry line passes the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Control characters (other than none here) would break the plain-text
    # gate and the judge's reading of the line.
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry contains control characters")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Read back what we wrote: the file on disk must be the entry, byte for
    # byte, before the run can count as a success.
    if open(path, encoding="utf-8").read() != ENTRY:
        raise ValueError(f"read-back mismatch on {path}")
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
