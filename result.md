# A uniform bound on collective Clifford gain

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90277 / 18 December 2026 UTC

**Partial result.** For [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) we obtain, uniformly over the state and the number of copies,
$$
 R_n=O\left(\frac{n}{(\log n)^{3/2}}\right).
$$
For states with bounded single-copy depth the ratio is even $O(n(\log\log n/\log n)^2)$. We do not close the gap to the $\sqrt{n/2}$ construction. Our [earlier bound](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/orbit.md) was $O(n\log\log n/\log n)$ without restrictions. The matching upper bound under a sum-of-squares hypothesis in the proposal does not cover arbitrary states.

## Setting

Let $M_k$ be the maximum of minus the energy for the Hamiltonian $-\sum_{i=1}^{nk} Z_i$ on $k$ independent copies of a fixed $n$-qubit state $\rho$, optimizing over a joint Clifford with no ancilla or discards. Set $M=M_1>0$; $R_n$ is the supremum of $M_k/(kM)$ over all such states and positive integers $k$.

For Hermitian Pauli representatives use unsigned labels $u\in\mathbb F_2^{2n}$ with the standard alternating form. Orthogonality means commutation. Put $b(u)=|\operatorname{Tr}\rho P_u|$ and $b(0)=1$. A word $w=(u_1,\ldots,u_k)$ has weight $\prod_i b(u_i)$. Its support consists of the copies where $u_i\ne0$.

$M_k$ is the maximum sum of weights of independent, mutually commuting words. Indeed, by [Kerzner et al., Theorems V.1–V.2](https://arxiv.org/abs/2611.35309v1), the Clifford orbit of the $nk$ field labels consists of the independent commuting lists of that length, with arbitrary signs. Shorter independent isotropic lists can be extended by choosing a new vector in the orthogonal complement outside the span until dimension $nk$. The weights factor by the product state. In particular every nonidentity bias is at most $\min(M,1)$.

Our approach uses a coloring controlled by **commuting rank**, then samples a commuting set on each copy. The sampling law must keep biases close to one with probability close to one, since the support size has no uniform bound.
