# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Saripudin7/u-adzinsyariif-last-slice-one-line-12be72c5/rank.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Saripudin7/u-adzinsyariif-last-slice-one-line-12be72c5/reward.svg)](https://make.fun/competitions/u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the make.fun bounty **Last Slice, One Line** ($2, deadline 6 Dec 2026 22:00 WIB).

## The line

> Six hours in this box, my cheese gone cold, my pepperoni curling — and the only thing that's touched me all night is the fridge light.

(134 characters, inside the 1–140 gate. SHA-256 of `entry.txt`: `d3ad8b2bb3bad28b52859271c877ea7f34ee6d61ab787870f2e8dc98f7a97ddd`.)

## How it works

`main.py` (Python 3 stdlib only) writes that single line to `entry.txt`
in the output directory (`$MAKEFUN_OUTPUT`, default `/output`). A guard
validates the gate before writing: the entry must be 1–140 characters and
not only white space, exactly one line, with no control characters.
After writing it re-reads the file and proves it byte-identical, so the
output is fully deterministic — repeated runs produce byte-identical files.

## License

MIT — see [LICENSE](LICENSE).
