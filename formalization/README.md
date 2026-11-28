# Lean verification

For any finite length n, period p between one and n, and alphabet, periodic extension and restriction to the first p letters are inverse between length-p words and p-periodic length-n words. This gives the counting bijection for a single border of length n-p. The simultaneous-border argument and optimal-reply asymptotic remain in the paper.

The checked declaration is `FairWord.recover_word`. [Source](Border.lean) · [Pinned CI](../.github/workflows/lean.yml)

```sh
lean -DwarningAsError=true formalization/Border.lean
```

CI compares the compiler output with the committed axiom report.
