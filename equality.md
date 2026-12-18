# Recovering the input state

There are only finitely many possible end biases for this fixed state. Thus all but $o(k)$ of the $nk$ rows are noncentral pairs with **both** end biases equal to $d=\sqrt w$. Call these good. In particular $d\le M$.

On each unordered pair choose a largest locally commuting subset of its good rows. The sum of their scores over all pairs is at least
$$
 \sum_{\text{good }e} w_e^2=k M^2/2-o(k)
$$
by the sampling argument applied to just the good rows: a deterministic maximum dominates the mean. Use the anchor construction for these choices, still keeping the original witnesses. Write $X,Y$ for the two totals charged to a nonempty chosen pair, and $X_{ij}$ for the charge at $i$ due to partner $j$ (zero if absent). These are multiples of $d$. The page 6 estimate is now an identity for the slack:
$$
 kM^2-2\sum_{\text{chosen }e} w_e
 =\sum_{\text{nonempty pairs}}\big((X-d)^2+(Y-d)^2\big)
 +\sum_i\left(M^2-\sum_j X_{ij}^2\right).
$$
Indeed each chosen row other than the anchor contributes one charge $d$ and the anchor two. All terms are nonnegative and the left side is $o(k)$.

Except at $o(k)$ copies, every positive charge total is $d$, since a larger one costs at least $d^2$ in the first sum. A copy with two or more positive totals costs at least $2d^2$ in the second by $\sum_j X_{ij}\le M$. A copy with none costs $M^2$. Thus $k-o(k)$ copies each cost $M^2-d^2$, forcing $M=d=1/\sqrt{2n}$.

Every two distinct positive-bias labels with one of bias $M$ must anticommute, since otherwise they are independent commuting labels of total bias above $M$. At a copy the good rows have distinct labels. Indeed a repetition with the same partner would force the opposite labels to commute, hence to coincide too. A repetition with another partner would anticommute locally with the first row's witness and have no second shared copy to cancel the sign.

There are $2nk-o(k)$ good incidences, so some copy has at least $2n$ distinct maximal labels. They anticommute and exhaust the squared-bias budget one, excluding any further positive bias. Their binary Gram matrix has zeros on the diagonal and ones elsewhere and is invertible for even size $2n$. The orbit and sign theorems on p. 1 and Pauli expansion now identify the state. In a finite optimizing frame the same argument after repetition makes every row good. All $2n$ incidences at each copy must use one partner because their labels anticommute. Thus $k$ is even. Conversely pairing the copies achieves equality for all even $k$.
