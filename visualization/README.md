# Illustrated reader guide

Open index.html in a browser. The explorer computes exact rational probabilities for binary words of length three through nine.

The ordinary best reply prepends one of two bits to W, the first word with its final bit removed. The graph shows W = 010010. Its period-3 edges are (1,4), (2,5), (3,6). The period-5 edge is (1,6). They form two components, so just two free bits survive the four equality constraints. This example illustrates the forest estimate used to bound the expected smaller border penalty.

Run \`python3 render.py\` with Pillow 11 or later to reproduce the GIF.

The explorer passed offline Chrome replay at 324, 390 and 1280 pixels, including a constant-word edge case.
