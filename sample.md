# Keeping a product of biases

Choose a random commuting set of nonidentity labels on one copy. Put $a_j=2^{-j/2}$ for $j\ge1$.

* With probability $3/4$ take all labels of bias **strictly greater** than $a_1$. They commute since two anticommuting biases have squared sum at most one.
* For each $j\ge2$, with probability $a_j^2/2$ choose a uniformly random color of $S_{a_j}$ and retain its labels of bias in $(a_j,a_{j-1}]$. Add all labels of bias strictly above $\sqrt{1-a_j^2}$. These added labels commute with one another and with every retained label by the same squared-sum test.

The probabilities sum to one. If $b>a_1$, the only possible failures are on branches with $a_j^2\le1-b^2$, whose probabilities sum to at most $1-b^2$ by the geometric series. Thus success has probability at least $b^2$, including when $b=1$.

If $0<b\le a_1$, let $a_j<b\le a_{j-1}$. Success has probability at least
$$
 \tfrac12 a_j^2 e^{-T(a_j)}
 \ge (b^2/4)e^{-T(a_j)}
 \ge b^6 e^{-T(a_j)}.
$$
The right endpoint belongs to this interval, ensuring coverage of exact dyadic squared biases, in particular $b=a_1$.

**Product lemma.** Given nonidentity labels on distinct copies with product of biases at least $h$, $0<h\le1$, independent choices keep all of them with probability at least
$$
 h^6 e^{-3T(h)}.
$$
Indeed, for each of the $m$ biases $b\le a_1$ necessarily $b\ge h$. By homogeneity and monotonicity,
$$
 T(a_j)\le 2(h/b)T(h):
$$
the ratio of the first arguments of $F$ is $h/a_j\le\sqrt2 h/b$, and that of the second arguments is $h^2/a_j^2\le 2h/b$. If $m\ge1$, each $h/b$ is at most the product of the other biases and hence at most $2^{-(m-1)/2}$. Since $m2^{-(m-1)/2}\le3/2$ (check through three, then decreasing), the total entropy penalty is at most $3T(h)$. Multiplying the remaining powers proves the lemma, including an empty product.
