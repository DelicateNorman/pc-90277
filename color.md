# Coloring with dependent labels

For a set of nonzero vectors in a finite alternating binary space, its commuting rank is the maximum size of a linearly independent mutually orthogonal subset. Let its opposite parameter be the maximum size of a pairwise nonorthogonal set (no independence condition).

**Lemma.** If these parameters are at most $a,d$, the set can be partitioned into at most $\binom{a+d}{a}$ mutually orthogonal classes. The form can be degenerate.

Induct on $a+d$. The empty set requires at most one class; if either parameter vanishes there are no vectors. Otherwise choose a vector $p$ of the set.

* The vectors nonorthogonal to $p$ have parameters at most $a,d-1$, because $p$ extends any pairwise nonorthogonal set there.
* In the part orthogonal to $p$, project into $p^\perp/\langle p\rangle$ with the induced alternating form. Discard the zero image and merge coincident images. Independent mutually orthogonal images lift to an independent mutually orthogonal list which can be extended by $p$. Pairwise nonorthogonal images lift to a pairwise nonorthogonal set. The parameters of the projected set are therefore at most $a-1,d$. Pull back its classes, putting the zero image into any class or one class of its own if no nonzero image exists.

Use disjoint palettes on the two parts and apply Pascal's rule. This quotient is essential for the claimed decrease in the rank bound: merely deleting $p$ may leave the rank unchanged.

## Application at a bias threshold

Write $S_t=\{u\ne0:b(u)\ge t\}$, $0<t\le1$. Its commuting rank is at most $M/t$. Its opposite parameter is at most $t^{-2}$: squaring a sum of pairwise anticommuting Hermitian Paulis with their signed expectations as coefficients gives the sum of squared coefficients times the identity. Variance nonnegativity bounds this sum by one.

Using natural logarithms define
$$
 F(x,y)=x\log(1+y/x)+y\log(1+x/y),\qquad
 T(t)=F(M/t,t^{-2}).
$$
$F$ is increasing in each coordinate and positively homogeneous. For positive integers $a,d$, the term with $a$ successes in a binomial law of parameters $a+d,a/(a+d)$ gives $\log\binom{a+d}{a}\le F(a,d)$. The lemma with integer floors therefore colors $S_t$ with at most $\exp T(t)$ classes. Empty sets can always use an empty class. There is no independence requirement on $S_t$ itself.
