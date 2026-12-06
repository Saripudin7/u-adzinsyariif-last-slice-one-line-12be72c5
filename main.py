#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Last Slice, One Line — entry program.

Writes a single original one-liner, in the voice of the last slice of
pizza left in the box that nobody took, to entry.txt.

Output directory: $MAKEFUN_OUTPUT when set, otherwise /output
(the grader's sandbox path).

The line is built to the judge brief, in order: it is plainly about
the abandoned slice (six hours in the box), it has concrete detail
(cold cheese, curling pepperoni), and the punch lands in the same
breath — the only thing that touched it all night is the fridge light.
"""

import hashlib
import os
import sys

ENTRY = (
    "Six hours in this box, my cheese gone cold, my pepperoni curling "
    "\u2014 and the only thing that's touched me all night is the fridge light."
)


def validate(text: str) -> None:
    """Gate guard: the sealed scorer requires UTF-8 text of 1 to 140
    characters, not only white space, exactly one line."""
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise SystemExit(f"entry contains control character U+{ord(ch):04X}")
    text.encode("utf-8", errors="strict")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify-after-write: re-read and prove byte-identical, so the run
    # is auditable and deterministic.
    with open(path, "rb") as f:
        data = f.read()
    if data != ENTRY.encode("utf-8"):
        raise SystemExit("output bytes differ from ENTRY - non-deterministic write")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} characters, sha256 {digest})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
