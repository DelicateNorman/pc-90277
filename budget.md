# A finite bound from two budgets

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90277 / 18 December 2026 UTC

We give a second argument independent of the sampling law in the [first proof](proof.pdf). It improves the leading constant of our general upper estimate and supplies a finite bound. Throughout, $\log$ is natural.

**Theorem.** For [the collective Clifford problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695),
$$
 R_n\le\sum_{j=1}^n \min\left(1,\frac{C_*}{(\log(j+1))^{3/2}}\right),
 \qquad
 \limsup_{n\to\infty}\frac{R_n(\log n)^{3/2}}{n}
 \le C_*<1.989.
$$
Here $C_*=K^{3/2}$, where $K$ is the maximum on $0<s<1$ of
$$
 \frac{-s\log s-(1-s)\log(1-s)}{s^{2/3}(1-s)^{1/3}}.
$$
The quotient tends to zero at both ends. This is the constant for our bound, not a claim of optimality. The unrestricted $\sqrt{n/2}$ asymptotic remains open.

**Exact restricted result (pp. 4–9).** Suppose on every list of up to $2n$ nonidentity labels, a commuting subset can be sampled with inclusion probabilities at least the squared biases. For $n\ge512$ the optimal ratio over such states and copy counts is exactly $\sqrt{n/2}$, and only the flat anticommuting state up to Clifford equivalence attains it, even allowing a supremum over copy counts.

The restriction matters. The [24-label certificate of our PC-90154 solution](https://github.com/DelicateNorman/pc-90154/blob/a4384ee604ea21688873ac57fbeb48a6e3f7ba6d/proof.md) has no commuting triple but squared biases summing to at least $24(12241/40218)^2>2$. The expected subset size would be impossible. Appending maximally mixed qubits with identity on those factors preserves the obstruction at every $n\ge12$.

## Assigning a frame

Write $M=M_1(\rho)>0$ and $M_k$ for the depth with $k$ copies. By [Kerzner et al., Theorems V.1–V.2](https://arxiv.org/abs/2611.35309v1), $M_k$ is the maximum total absolute expectation of $nk$ independent mutually commuting Pauli words. Independence is over the binary field on unsigned labels. On one copy any independent commuting list scores at most $M$, by isotropic completion and sign freedom.

For an optimal frame assign each row to one copy so the assigned projections on each copy are independent. Expand a nonsingular square minor on all rows by column groups indexed by copy. A nonzero summand gives the required partition into row sets with invertible local minors. This was used in [our proposal](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/orbit.md).

The next step treats the whole complement of the assigned copy as one system. This is also valid when it is empty: the complementary observable is then the scalar identity.
