# An implication for simultaneous Pauli covers

The unconditional theorem ends on page 3. Here is a separate bound under a hypothesis on the **single** state. For $q>1$ call a state **locally $q$-coverable** here if for every list of at most $2n$ distinct nonidentity labels on one copy there exists a distribution on commuting subsets with inclusion probabilities at least $|\operatorname{Tr}(\rho P)|^q$ simultaneously on that list. The distribution may depend on the list. Always include the identity in addition.

In every assigned group,
$$
 \sum_i a_i b_i^q\le M,\qquad \sum_i a_i^{q+1}\le M. \tag{4}
$$
There are at most $2n$ rows in the group by local linear independence. Thus in any one copy they request at most $2n$ distinct labels. For the first inequality choose a set independently on each complementary copy, shared across the rows in this group. Keep a row if all complementary factors are included. Each row is kept with probability at least $b_i^q$, and surviving complementary tuples commute, so the surviving assigned labels commute as well. For the second inequality sample on the assigned copy itself. In both cases the surviving assigned labels are independent and their absolute expectations sum to at most $M$. Take expectations.

For $d$ rows, Hölder gives $\sum a_i b_i\le M^{1/q}(\sum a_i)^{1-1/q}$. Use first $\sum a_i\le dM$, then $\sum a_i\le d^{q/(q+1)} M^{1/(q+1)}$ from (4). Divide by $M$ and average the two resulting bounds separately by concavity in $d$. This yields
$$
 \frac{M_k}{kM}\le
 \min\{n^{1-1/q},(n/M)^{(q-1)/(q+1)}\}. \tag{5}
$$

In particular any universal polynomial fractional coloring theorem for [PC-90154](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805) with exponent $q>1$ would give the first bound in (5) for $R_n$, **without a prefactor**, by the [simultaneous-cover criterion, Theorem 2 of our solution](https://github.com/DelicateNorman/pc-90154/blob/a4384ee604ea21688873ac57fbeb48a6e3f7ba6d/proof.md). That universal premise is open.

This is not a general quadratic cover claim: see [Stempin et al., Theorem A](https://arxiv.org/abs/2608.20113v1) and [our lower bound #2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193). Pages 5–7 improve the factor in (5) for $q\ge2$ and obtain the proposed leading constant within the $q=2$ class.
