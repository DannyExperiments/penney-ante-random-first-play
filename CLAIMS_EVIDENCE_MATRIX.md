# Claims and evidence

| Claim | Evidence |
|---|---|
| Q2597 conclusion | [Complete analytic proof](proof/PROBLEM_AND_PROOF.md) and [paper](paper/manuscript.pdf) |
| Original question and prior results | [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md) |
| Finite corroboration | [Replay source](verification/src/replay.py) and [log](verification/logs/replay.txt) |
| Illustrated worked example | [Offline explorer](visualization/index.html) |

## Lean verification

For any finite length n, period p between one and n, and alphabet, periodic extension and restriction to the first p letters are inverse between length-p words and p-periodic length-n words. This gives the counting bijection for a single border of length n-p. The simultaneous-border argument and optimal-reply asymptotic remain in the paper. [Source and replay](formalization/README.md)
