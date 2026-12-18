# Uniform and state-dependent rates

Put $z=Mh$. Since $h^2=pM$,
$$
 T(h)=p^{-2/3}\left[z^{1/3}\log(1+z^{-1})+
 z^{-2/3}\log(1+z)\right]\le\tfrac92 p^{-2/3}. \tag{2}
$$
Indeed $\log(1+x)\le x^a/a$ for $0<a\le1$ by integrating $1/(1+t)\le t^{a-1}$. Apply this with $a=1/3$ and $2/3$. For $\log n>54$ take $p=(54/\log n)^{3/2}$. Then $3T(h)\le(\log n)/4$, and (1) gives
$$
 \frac{M_k}{kM}\le 1+np+2p^{-6} n^{1/4}.
$$
The last term is $o(np)$ independently of the state and copy count. The same bound holds in the easy case before (1), so it holds for $R_n$.

## Bounded single-copy depth

For $0<M\le B$ use $\log(1+z)\le z$ in the unscaled expression for $T$:
$$
 T(h)\le \sqrt{M/p}\left[1+\log(1+M^{-3/2}p^{-1/2})\right].
$$
For $0<p<1$ the logarithm is at most $\log(1+p^{-1/2})+\tfrac32\max(0,\log(1/M))$. Since $\sqrt M\log(1/M)$ is bounded above, $T(h)\le C_B p^{-1/2}\log(e/p)$ even as $M$ tends to zero. Taking $p=K_B(\log\log n/\log n)^2$ with a sufficiently large fixed $K_B$ gives $3T(h)\le(\log n)/4$ for large $n$, proving the second rate.

The argument does not assume any bound on total purity or the number of nonzero Pauli expectations. Nor does it give a polynomial bound in $1/t$ on the fractional chromatic number of arbitrary $S_t$. The dependence on $M$ is crucial; compare [Stempin, Llorens and Huber, Theorem A and Question 8](https://arxiv.org/abs/2608.20113v1). We use neither a squared-bias sum bound by commuting size nor a conjecture on graph invariants.
