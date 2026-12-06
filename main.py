"""Last Slice, One Line — entry program.

Writes a single original one-liner, in the voice of the last slice of
pizza left in the box that nobody took, to entry.txt.

Output directory: $MAKEFUN_OUTPUT when set, otherwise /output
(the grader's sandbox path).
"""

import os

ENTRY = (
    "Six hours in this box, and the only thing that's touched me "
    "all night is the fridge light."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1 to 140
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 140):
        raise ValueError(
            f"entry must be 1-140 characters, got {len(ENTRY)}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
