# Exact optimum under local square inclusion

**Theorem.** Suppose the state is locally $q$-coverable as on page 4 for some $q\ge2$. Put $D_q=2^{(q+1)/(q(q-1))}$ and $T=2^{-1/q}n^{1-1/q}$. For every copy count $k$,
$$
 \frac{M_k}{kM}\le T
 \quad\text{if}\quad
 T\ge q,\qquad (1-1/q)T\ge D_q^2 n^{1-2/q}. \tag{8}
$$
Both conditions hold for sufficiently large $n$ at any fixed such $q$.

If $M\ge D_q n^{-1/q}$ then (5) already bounds the entire ratio by $T$. Otherwise each row of support at least three has weight at most $M^3$, also when $M>1$. These rows together cost at most $\ell n M^2\le\ell D_q^2 n^{1-2/q}$ in units of $kM$. The reserve costs exactly $z$ and (7) bounds the rest. By weighted arithmetic-geometric mean,
$$
 (1-\ell)^{1-1/q}(1-z)^{1/q}
 \le 1-(1-1/q)\ell-z/q.
$$
The two conditions in (8) therefore pay for all remaining terms.

## The square case

For $q=2$ we have $D_q^2=8$. Both conditions hold for $n\ge512$, including equality in the second at 512. Thus **for every integer $n\ge512$, the supremum over locally 2-coverable states and all copy counts equals $\sqrt{n/2}$**.

For the lower bound use the [proposal's construction](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/family.md). Take the $2n$ generators $\Gamma_j=Z_1\cdots Z_{i-1}P_i$ for $i=1,\ldots,n$ and $P=X,Y$, and the flat state
$$
 \rho_*=2^{-n}\left(I+(2n)^{-1/2}\sum_{j=1}^{2n}\Gamma_j\right).
$$
The generators anticommute pairwise, so their normalized sum squares to $I$, proving positivity. Their binary Gram matrix is nonsingular (p. 9). Only the generators have nonzero nonidentity bias, equal to $1/\sqrt{2n}$, so $M=1/\sqrt{2n}$. Sample one uniformly with the identity. The $2n$ doubled generators commute, are independent by projection, and give score one on two copies. This attains the upper bound.

The [earlier restricted hypothesis](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/restricted.md) that the largest $2n$ squared nonidentity biases sum to at most one suffices: on each requested list sample a singleton with the corresponding squared probability, leaving the rest for the empty set. The inclusion is strict. A computational basis state admits a deterministic commuting set, yet this sum equals $2n$ for $n\ge3$. We do not assert the cover premise for every state. The unrestricted conclusion remains the one on page 1.
