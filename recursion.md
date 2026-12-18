# Weighted graph recursion

For the rows assigned to one copy let $a_i$ be the absolute expectation on that copy and $b_i$ that on all other copies. Set $x_i=a_i/M,\ y_i=b_i^2$. Row $i$ has score $x_i\sqrt{y_i}$ in units of $M$.

Join two rows if their assigned projections anticommute. This is **exactly** the graph defined by anticommutation of their complementary projections, since the two signs multiply to $+1$. Every independent set in this graph has $\sum x_i\le1$ by the local linear independence and the definition of $M$. Every clique has $\sum y_i\le1$: a sum of pairwise anticommuting Hermitian involutions weighted by their signed expectations squares to the sum of squared expectations times the identity. Its nonnegative variance gives the inequality.

## Lemma for arbitrary graphs

Suppose the nonnegative weights $x_i,y_i$ of a graph with $m$ vertices satisfy $\sum x_i\le A$ on every independent set and $\sum y_i\le B$ on every clique. Suppose $x_i\sqrt{y_i}\ge p>0$ everywhere. Then
$$
 m+1\le\exp L(A,B),\qquad L(A,B)=K(A^2B/p^2)^{1/3}. \tag{3}
$$
Induct on $m$, starting at zero. For a nonempty graph $A,B>0$. Choose any pivot of weights $x,y$. Its nonneighbors other than itself have budgets $(A-x,B)$; its neighbors have $(A,B-y)$. In fact the pivot can extend every independent set of the first group and every clique of the second. Their two sizes **plus one each** add up to $m+1$.

Write $L=L(A,B)$ and $r=x/A,\ t=y/B$. By concavity, $(1-r)^{2/3}\le1-2r/3$ and $(1-t)^{1/3}\le1-t/3$. Hence the two new potentials drop by at least $u=2Lr/3$ and $v=Lt/3$. For $0<s<1$, weighted arithmetic-geometric mean gives
$$
 su+(1-s)v\ge L(sr)^{2/3}((1-s)t)^{1/3}
 \ge K s^{2/3}(1-s)^{1/3}
 \ge -s\log s-(1-s)\log(1-s).
$$
The middle step uses $x^2y\ge p^2$. Taking $s=e^{-u}/(e^{-u}+e^{-v})$ gives $\log(e^{-u}+e^{-v})\le0$. Thus the two induction bounds sum to at most $e^L$, proving (3).
