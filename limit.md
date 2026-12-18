# Equality even after regularization

**Rigidity.** Fix $n\ge512$ and a locally 2-coverable state. Its supremum over $k$ equals $T=\sqrt{n/2}$ if and only if it is Clifford equivalent to the flat anticommuting state on page 7. In that case equality at a finite copy count is possible exactly for even $k$.

Suppose the supremum is $T$. Take frames on $k\to\infty$ copies approaching this ratio; a finite optimizer could also be repeated on disjoint blocks. Keep the state and $n$ fixed throughout. By (5), $M\le\sqrt{8/n}$. Page 7 gives
$$
 T-o(1)\le z+\ell nM^2+T(1-\ell/2-z/2).
$$
Since $T/2>1$ this gives $z=o(1)$; also $\ell=o(1)$ unless $n=512$ and $M=\sqrt{8/n}$.

## The boundary case

In this case the second bound in (5) is exactly $T$. Use the full assignment from page 1. From (4) and Cauchy–Schwarz on all $nk$ rows,
$$
 \sum_i a_i^3\le kM,\qquad
 \sum_i a_i b_i\le (kM\sum_i a_i)^{1/2},\qquad
 \frac{\sum_i a_i}{nk}\le (M/n)^{1/3}=:c.
$$
Thus near equality forces the average of $a_i$ to tend to $c=M/2$. The average of $(a_i-c)^2(a_i+2c)=a_i^3-3c^2a_i+2c^3$ tends to zero, so all but $o(k)$ rows have $a_i\le3M/4$. For those of support at least three use $3M^3/4$ instead of $M^3$. This saves at least $\ell n M^2/4-o(1)$ in the preceding upper bound, forcing $\ell=o(1)$ here too.

## A fixed positive row weight

The noncentral pair score is now $kMT-o(k)$. Pad the list of its weights with zeros to length $nk$. Put $w=M/\sqrt{2n}$. By the sampling argument on p. 6,
$$
 \sum_e w_e^2\le\sum_e w_e(a_e^2+b_e^2)/2\le kM^2/2,
$$
where $a_e,b_e$ now denote the two end biases. The sums on this line may omit the padding. Consequently the padded sum of $(w_e-w)^2$ and the unpadded sum of $w_e(a_e-b_e)^2$ are both $o(k)$.
