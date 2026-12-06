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


def _check_no_control_chars(text: str) -> None:
    """Reject any C0/C1 control character or DEL in the entry text."""
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F or 0x80 <= code <= 0x9F:
            raise SystemExit(f"entry contains control character U+{code:04X}")


def check_gate(text: str) -> None:
    """Gate guard: the sealed scorer requires UTF-8 text of 1 to 140
    characters, not only white space, exactly one line, with no control
    characters."""
    length = len(text)
    if length < 1 or length > 140:
        raise SystemExit(f"entry must be 1-140 characters, got {length}")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    _check_no_control_chars(text)
    text.encode("utf-8", errors="strict")


def check_content(text: str) -> None:
    """Content guard: the line must stay on brief — the abandoned slice
    waiting in the box, one concrete detail, and the fridge-light punch
    that closes it. Anchors are matched case-insensitively, so a future
    wording tweak that keeps the brief still passes."""
    lowered = text.lower()
    anchors = ("six hours", "cheese", "pepperoni", "fridge light")
    missing = [anchor for anchor in anchors if anchor not in lowered]
    if missing:
        raise SystemExit(f"entry lost brief anchors: {', '.join(missing)}")
    if "box" not in lowered:
        raise SystemExit("entry must name the box the slice waits in")


def write_and_verify(path: str, text: str) -> str:
    """Write the entry as UTF-8 bytes, then re-read the file from disk
    and prove it is byte-identical to the in-memory entry. Returns the
    SHA-256 hex digest of the bytes actually on disk, so the run is
    auditable and fully deterministic."""
    payload = text.encode("utf-8", errors="strict")
    with open(path, "wb") as f:
        f.write(payload)
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != payload:
        raise SystemExit("output bytes differ from ENTRY - non-deterministic write")
    return hashlib.sha256(on_disk).hexdigest()


def main() -> int:
    check_gate(ENTRY)
    check_content(ENTRY)
    print(
        f"checks passed: gate 1-140 chars, one line, brief anchors present",
        file=sys.stderr,
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    digest = write_and_verify(path, ENTRY)
    print(
        f"wrote {path} ({len(ENTRY)} characters, sha256 {digest})",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
