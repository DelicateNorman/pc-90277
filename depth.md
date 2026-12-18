# Exact gain at small single-copy depth

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90277 / 18 December 2026 UTC

For the [collective Clifford question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) let $M=M_1(\rho)>0$, $s=M\sqrt{2n}$ and $T=\sqrt{n/2}$. We use no assumption on the existence of random commuting covers.

**Theorem.** For $n\ge18$ and $0<M\le\sqrt{2/n}$, every copy count satisfies
$$
 \frac{M_k(\rho)}{kM}\le
 \begin{cases}
 \max(1,sT) & 0<s<1,\\
 T(s+2/s)/3 & 1\le s\le2 .
 \end{cases}
$$
In particular the supremum in this class is exactly $T$. Even taking a supremum over $k$ for a fixed state, only Clifford images of
$$
 2^{-n}\left(I+\frac{1}{\sqrt{2n}}\sum_{a=1}^{2n}\Gamma_a\right)
$$
attain $T$, where the $\Gamma_a$ are pairwise anticommuting Hermitian Pauli generators, for instance $Z_1\cdots Z_{i-1}X_i$ and $Z_1\cdots Z_{i-1}Y_i$ for $1\le i\le n$. For these states the optimizing finite counts are precisely the even ones. This leaves larger depths in the unrestricted asymptotic question.

## Frame formulation

Write $b(v)$ for the absolute expectation of the unsigned nonidentity Pauli label $v$. By [Kerzner et al., Theorems V.1–V.2](https://arxiv.org/abs/2611.35309v1), $M_k$ is the largest total score of $nk$ independent commuting Pauli words, with score the product of biases on the nonidentity copies (the support). Independence is binary on unsigned labels. Any independent commuting list on one copy scores at most $M$ by isotropic completion and sign freedom. In particular $b(v)\le M$.

The first bound, $\max(1,nM)$, holds at every $n$ and is sharp at each prescribed $0<M\le1/\sqrt{2n}$. Pages 2–3 give a sharp sufficient threshold in terms of the largest bias, and characterize all maximizers of the first bound. For the second bound on pp. 4–5 we use the following accounting.

**Reserve rows.** Take an optimal frame. Call a support-two row central if at one end its label commutes with all support-two projections there. This is equivalent at both ends by global commutation. Reserve the central rows and all support-one rows; all their labels commute locally with each other and with all support-two projections.

Assign each reserve row to a copy in its support so the assigned labels are locally independent: expand an invertible maximal minor of the reserve rows by copy column groups and use a nonzero term of this block expansion. Let $Mz_i$ be the sum of assigned biases at copy $i$ and put $z=\sum_i z_i/k$. Then $0\le z_i\le1$. There are at least $kz$ reserve rows, and their total score is at most $kMz$, since every other factor is at most one. This $z$ measures assigned charges, which can exceed the actual reserve score divided by $kM$.
