# Ordering the scores and checking the constant

If $p$ is the positive $j$th largest normalized row score in one assigned group, apply (3) to its top $j$ rows with $A=B=1$. Thus $p\le(K/\log(j+1))^{3/2}$, and also $p\le1$. A zero score satisfies both bounds as well. Denote their minimum by $f(j)$, and set $S(d)=\sum_{j=1}^d f(j)$ with $S(0)=0$.

The $k$ group sizes $d_i$ sum to $nk$. Since $f$ is nonincreasing, $\sum_i S(d_i)\le kS(n)$: transferring one unit from an above-average group to a below-average one cannot decrease the sum. This proves the finite bound even with empty groups. For the limit split off the first $\lfloor n/(\log n)^2\rfloor$ terms, bounding them by one; the rest have $\log(j+1)\ge\log n-2\log\log n$. This gives the asserted limsup.

## Exact comparison

Use $z=s/(1-s)$. We maximize
$$
 z^{1/3}\log(1+1/z)+z^{-2/3}\log(1+z).
$$
Its derivative has the sign of $g(z)=z\log(1+1/z)-2\log(1+z)$. Here
$$
 g'(z)=\log(1+1/z)-3/(1+z),\quad
 g''(z)=(2z-1)/(z(1+z)^2).
$$
So $g'$ decreases from positive infinity to a negative value at $1/2$, then increases to zero. Since $g(0+)=0$ and $g$ tends to negative infinity, there is exactly one positive root $z_*$ and it gives the maximum.

Set $a=19099/100000,\ b=191/1000$. Rational bounds give $g(a)>0>g(b)$ and
$$
 C_*^2=27\log^3(1+z_*)/z_*^2
 \le 27\log^3(1+b)/a^2<(1989/1000)^2.
$$
For reproduction use $w=(x-1)/(x+1)$ for each logged argument $x>1$. Bound $\log x$ from below by $2\sum_{j=0}^{31}w^{2j+1}/(2j+1)$ and from above by adding $2w^{65}/(65(1-w^2))$, by integrating the geometric series. See [the exact check](budget_check.py).
