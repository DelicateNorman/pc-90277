# A sharp threshold for activation

Let $t=\max_{v\ne0} b(v)$, so $0<t\le\min(1,M)$. Here $n$ and $M$ are unrestricted. We first prove
$$
 \frac{M_k}{kM}\le 1+\frac{t}{M}(nt-1)_+\le\max(1,nt)\le\max(1,nM).
 \tag{1}
$$
In particular **no state with $t\le1/n$ gains anything from collective processing**. For $n>2$ the threshold cannot be increased: take the flat example with coefficient just above $1/n$.

## A capacity argument on supports

Among maximum-score frames take one minimizing total support size. Let the singleton rows at copy $i$ have total bias $a_i$ and count $q_i$. Any nonzero projection there of a nonsingleton row lies outside their span. Otherwise adding the appropriate singleton rows would erase the factor, preserving commutation and independence, never decreasing score and strictly decreasing support. This also works for zero scores and factors of bias one.

That projection commutes with the singletons, hence its bias is at most $\min(t,M-a_i)$. Consequently a nonsingleton of score greater than $ut$, $u\ge0$, is supported entirely on
$$
 S(u)=\{i:\min(t,M-a_i)>u\}.
$$
Indeed the remaining factors include at least one more nonidentity label. All these rows together with the singletons on $S(u)$ are independent and commuting on $n|S(u)|$ qubits. An isotropic subspace has dimension at most half the ambient symplectic dimension. So there are at most $\sum_{i\in S(u)}(n-q_i)$ such nonsingletons.

Integrating the count in $u$ and multiplying by $t$ gives
$$
 M_k\le\sum_i\{a_i+(n-q_i)t\min(t,M-a_i)\}
 \le\sum_i\{M+(nt-1)\min(t,M-a_i)\}.
$$
This proves (1). Separate processing always gives at least $kM$.

## Attaining the envelope

For any prescribed $0<M\le1/\sqrt{2n}$ take the state on page 1 with the coefficient replaced by $M$. The sum of the $2n$ generators squares to $2nI$, giving positivity, and anticommutation makes the single-copy depth exactly $M$. On two copies all $2n$ diagonal products commute and are independent, so the gain ratio is at least $nM$. Together with separate processing this realizes $\max(1,nM)$ at every such depth. The [proposal](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/family.md) calculated the gain at each copy count for these examples. We next classify all states attaining this envelope.
