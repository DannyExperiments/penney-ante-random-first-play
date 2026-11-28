# Q2597: Random first play in Penney-Ante

**Theorem.** For independent fair coin tosses, if the first player chooses a uniform length-n word and the second player sees it and chooses a distinct word to maximize the chance of appearing first, then

    p_n = 2/3 + (2n/3) 2^(-n) + O(2^(-n)).

In particular the exact constant asked for in the stronger conjecture is 2/3. The proof is analytic; the replay script only checks examples.

## Exact source

Reed Phillips and A. J. Hildebrand, *The Number of Optimal Strategies in the Penney-Ante Game*, Integers 21 (2021), #A27, [final publication, §7, printed p. 23 = PDF p. 23](https://math.colgate.edu/~integers/v27/v27.pdf#page=23). After Conjecture 7.1 they propose equation (7.4), p_n−2/3 ∼ cn/2^n, “where c is a positive constant.” Here p_n is the average second-player win probability against a uniform first-player word in the **ordinary** game. In the [latest identified author version, arXiv:2107.06952v1](https://arxiv.org/pdf/2107.06952v1#page=24) the same equation is on published-style printed/PDF p. 24; use the journal p. 23 when citing the final article. [Pinned catalog entry](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/game_theory/foundations-zero-sum-matrix-games.md#q2597).

## 1. Correlation expansion

For equal-length words X,Y, let C(X,Y) sum 2^k over k≥1 for which the length-k suffix of X equals the length-k prefix of Y. This is twice the convention in the source, immaterial in its odds formula. For distinct length-n words A,B, set U=C(A,A)−C(A,B), V=C(B,B)−C(B,A). The second player's win probability is U/(U+V) by [Conway's formula, Proposition 2.3, final p. 9](https://math.colgate.edu/~integers/v27/v27.pdf#page=9). By [Guibas–Odlyzko](https://doi.org/10.1016/0097-3165(81)90005-4), also stated on [final p. 4](https://math.colgate.edu/~integers/v27/v27.pdf#page=4), an optimal B can be taken from B_x=xW, where W is A without its last letter, and x is one of the two bits. Always omit a candidate equal to A; that happens only for the two constant A.

Write N=2^n and, for each legal candidate, use the following nonnegative corrections:

    a = C(A,A) - N
    b_x = C(B_x,B_x) - N
    e_x = C(A,B_x)
    d = C(B_x,A) - N/2.

For B_x versus A the length-(n−1) match is automatic, and the shorter matches are exactly the proper borders of W. Thus d does not depend on x. Every border of length k in a uniform binary word of length m, including overlapping borders, has probability 2^(-k): it is equivalent to period m−k, and the first m−k bits determine the rest. Consequently E[a]=n−1 and E[d]=n−2. For the second moment of any proper-border sum of an m-bit uniform word, with largest border length L (use L=0 if absent), the sum is at most 2^(L+1); its square has expectation at most 4(1+Σ_(k=1)^(m−1) 2^(2k)2^(-k))=O(2^m). This gives E[a²+d²]=O(N). Also B_x under uniform A is uniform conditional on first bit x, so E[b_x²]=O(N) for either x even after defining b_x on the rare invalid candidates.

For a legal B_x, every overlap of length k≥2 contributing to e_x gives a proper border of B_x of length k−1: delete the final bit of the suffix of A and of the matched prefix of B_x. The shortened suffix is a suffix of W, and thus of B_x. So e_x≤2+2b_x everywhere it is used.

The denominator U+V is uniformly ≥N/2. Indeed if at least one cross-correlation misses length n−1, the cross sum is ≤(N−2)+(N/2−2), while both autocorrelations are ≥N. If both cross-correlations contain length n−1, each word is the one-place shift of the other on overlapping positions. Then A_i=A_(i+2) for i≤n−2 and likewise for B; distinctness forces opposite alternating words. Each cross-correlation then has matched lengths at most n−1, n−3, ... and is ≤(N/2)/(1−1/4)=2N/3. Again U+V≥N/2.

For U=N+s with s=a−e_x and V=N/2+t with t=b_x−d, the exact identity is

    U/(U+V) − 2/3 = (s−2t)/(3(3N/2+s+t)).

Replacing the denominator by 9N/2 makes absolute error O((|s|+|t|)^2/N²), since the full denominator 3(U+V) is at least 3N/2. The previous moment bounds show that the expectation of the maximum error over the at most two legal candidates is O(1/N). Taking the maximum of the linear approximations therefore yields

    p_n = 2/3 + (2/(9N)) E[a+2d−min_(legal x)(e_x+2b_x)] + O(1/N).

The remaining step is to show that the expected minimum penalty is bounded uniformly in n.

## 2. Long borders penalizing both candidates are rare

Use 1-based indices for W of length m=n−1. Let L_x be the largest proper border length of B_x, or zero if no such border exists. A length-k border (1≤k≤m) of B_x occurs exactly when W has period p=n−k and W_p=x: the suffix of B_x consists of W_p,...,W_m, while its prefix is x,W_1,...,W_(k−1). In particular two candidate borders of lengths k and l of *different* x require different p=n−k and q=n−l, both periods of W, and W_p≠W_q.

Put g=gcd(p,q). If m≥p+q−g, the [Fine–Wilf theorem](https://doi.org/10.1090/S0002-9939-1965-0174934-9) makes W g-periodic, forcing W_p=W_q. Thus the event with opposite bits can occur only if m<p+q−g. At length M=p+q−g the graph with edges of differences p or q has exactly g components: each residue mod g contains at least one vertex, and Fine–Wilf says that any binary labeling constant on components is constant on each residue class, which rules out a split residue. The graph has (M−p)+(M−q)=M−g edges (p≠q); hence it is a forest. The period equality graph on 1,...,m is its induced subgraph, so is a forest too. For a uniform W the probability of satisfying its (m−p)+(m−q)=k+l−2 distinct edge equalities is precisely 2^(-(k+l−2)), because each tree requires a common bit. Ignoring W_p≠W_q only increases this upper bound.

Whenever both L_0 and L_1 are positive, their realized pair (k,l) is included among those joint events; otherwise 2^min(L_0,L_1)=1. We obtain

    E[2^min(L_0,L_1)] ≤ 1 + Σ_(k,l≥1) 2^min(k,l) · 2^(-(k+l−2))
                      = 1 + 4 Σ_(j≥1) (2j−1)2^(-j) < ∞.

Since b_x≤2^(L_x+1) and e_x≤2+2b_x, this is a uniform bound on the expected minimum penalty when both candidates are legal. On the two constant first words, the penalty for the sole legal candidate is O(N) and their total probability is 2/N, so they too contribute only O(1). Therefore

    E[a+2d−min_(legal x)(e_x+2b_x)] = (n−1)+2(n−2)+O(1)=3n+O(1).

Substitution proves the theorem and hence (7.4).
