# Random First Play in the Penney-Ante Game

[![Lean · periodic word bijection](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/lean.yml)
[![Repository verification](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/verify.yml)
[![Replay verification](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/penney-ante-random-first-play/actions/workflows/pdf.yml)
[![Version DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24624856)

Against a uniformly random first word of length n, the ordinary-game second player’s optimal win probability is **2/3 + (2/3)n·2⁻ⁿ + O(2⁻ⁿ)**. This proves Conjecture 7.1 and identifies c = 2/3 in its stronger form (7.4). [Original question](https://math.colgate.edu/~integers/v27/v27.pdf#page=23) · [Catalog Q2597](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/game_theory/foundations-zero-sum-matrix-games.md#q2597)

[Read the paper](paper/manuscript.pdf) · [LaTeX](paper/manuscript.tex) · [Full proof](proof/PROBLEM_AND_PROOF.md)

## Illustrated guide

![Period equality graph with four edges](visualization/construction.gif)

The ordinary best reply prepends one of two bits to W, the first word with its final bit removed. The graph shows W = 010010. Its period-3 edges are (1,4), (2,5), (3,6). The period-5 edge is (1,6). They form two components, so just two free bits survive the four equality constraints. This example illustrates the forest estimate used to bound the expected smaller border penalty.

[Download the offline explorer](https://raw.githubusercontent.com/DannyExperiments/penney-ante-random-first-play/v1.0.0/visualization/construction-explorer.zip) · [Explorer source](visualization/index.html) · [GIF renderer](visualization/render.py)

## Verification

Exact rational averages through n = 12, all possible replies through n = 7, and 3,160 two-period graphs at the Fine–Wilf threshold. The absorbing-chain cross-check covers all 1,288 distinct ordered pairs for n = 3–5. The headline result has an analytic proof. Run \`python3 verification/src/replay.py\` for the finite checks. [Expected output](verification/logs/replay.txt) · [Reproducibility](REPRODUCIBILITY.md) · [Citation](CITATION.cff)

## Lean verification

For any finite length n, period p between one and n, and alphabet, periodic extension and restriction to the first p letters are inverse between length-p words and p-periodic length-n words. This gives the counting bijection for a single border of length n-p. The simultaneous-border argument and optimal-reply asymptotic remain in the paper. [Source and replay](formalization/README.md)
