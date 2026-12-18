# Two endpoints and a dimension obstruction

Since $M\le1/3$, a row of support at least three scores at most $M^3\le M^2/3$. Let $h$ be the number of positive-score nonreserve rows divided by $k$, so $h\le n-z$. Use $M^2/3$ per such row plus (2)–(3) to get
$$
 \frac{M_k}{kM}\le z+\frac{hM}3+
 \frac{M}{3k}\sum_i\sum_{v\in J_i}(b(v)/M)^3
 \le z+\frac{(n-z)M}3+\frac{1-z}{3M}.
$$
The last bound has strictly negative slope $1-M/3-1/(3M)$, even at $M=1/3$. Its value at zero is $T(s+2/s)/3\le T$, with equality only at $1,2$.

## Rigidity even for unbounded copy counts

Fix $\rho$ and take a sequence approaching $T$, allowing constant sequences. At either possible endpoint the preceding bounds force $z\to0$, $h\to n$, and mean cubic sum per copy tending to $1/M^2$. But the set $J$ of **all** high labels of this state is fixed. Its normalized cubic sum is bounded by its normalized square sum, at most $1/M^2$. Hence both are $1/M^2$ and all high labels have bias $M$. No other nonidentity label can have positive bias: it would have to anticommute with them all, exceeding the squared-bias bound.

There are now $d=1/M^2$ positive labels. Every positive row lies in the direct sum of their local binary spans, of dimension at most $kd$. Independence implies $h\le d$. This excludes $s=2$, where $d=n/2$, **including** the threshold $n=18$ where long rows could tie the base allowance.

At $s=1$, $nM=T>1$, so the classification on page 3 applies directly and forces $r=0$. This proves all the equality assertions. For $s<1$ the bound on page 2 is strictly smaller than $T$.

## Scope

The two arguments play different roles. A capacity count handles the smallest depths, where the sharp answer grows linearly with depth once activation starts. For larger depths it matters that two sufficiently biased labels cannot be used together in a one-copy frame. Applying the squared-bias constraint only to these high labels suffices on $1\le s\le2$. This does not establish a squared-inclusion distribution for arbitrary lists. Nor does the bound at $s=2$ by itself give a uniform gap as $n$ varies.

For unrestricted depths see the [separate general bound](https://github.com/DelicateNorman/pc-90277/blob/20696cb86f01e396f399e1e16428ef58419ce0df/budget.pdf), which also obtains the conjectured optimum under a local inclusion hypothesis.
