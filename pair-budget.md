# Charging the anchor and sampling a pair

For one pair let $A$ be the largest end bias and $B$ the other end of its anchor. Let $X,Y$ be the sums of charges from this pair at the respective ends, so $X\ge A$, $Y\ge B$. Every nonanchor product is at most $A$ times its one charged bias. Thus the chosen score of this pair is at most
$$
 AB+A(X-A+Y-B)=A(X+Y-A)\le (X^2+Y^2)/2,
$$
by the nonnegativity of $(X-A)^2+(Y-A)^2$. Sum over the pairs. At copy $i$ the sum of squared noncentral pair charges (one total per incident pair) is at most the square of their sum, at most $(M-s_i)^2\le M(M-s_i)$. This proves (6). No assumption on the state beyond the original model was used.

## Sharper use of a simultaneous distribution

Assume the inclusion property on p. 4 for this state with $q\ge2$. Each pair supports at most $2n$ rows: these are independent and isotropic on the $2n$ qubits of that pair. For each nonempty pair, choose either end with probability $1/2$ and draw a commuting set for its list of distinct labels at that end. Include **all** noncentral rows on the pair whose label at this end belongs to that set. The choice is legitimate in (6) even with repeated local labels. If the end biases of row $e$ are $a,b$, the inclusion probability is at least
$$
 (a^q+b^q)/2\ge (ab)^{q/2}=w_e^{q/2}.
$$
Averaging (6) gives $\sum_e w_e^{1+q/2}\le kM^2(1-z)/2$ over all noncentral pairs. Let $\ell$ be the number of support-three-or-larger rows divided by $nk$ and put $N=n(1-\ell)$. There are at most $Nk$ noncentral pairs, so Hölder and also the bound $w_e\le M^2$ give
$$
 \frac{\sum_e w_e}{kM}
 \le\min\left\{NM,\;
  2^{-2/(q+2)} N^{q/(q+2)} M^{(2-q)/(q+2)} (1-z)^{2/(q+2)}\right\}.
$$
The first bound is increasing in $M$ and the second nonincreasing. Evaluating at their intersection $M=((1-z)/(2N))^{1/q}$ bounds this minimum by
$$
 2^{-1/q} n^{1-1/q}(1-\ell)^{1-1/q}(1-z)^{1/q}. \tag{7}
$$
When $N=0$ or $z=1$ the score is zero directly. No independence of the choices on different pairs is needed.
