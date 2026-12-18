# All maximizers at a prescribed depth

If $nM\le1$ every state at that depth attains the bound by separate processing. Suppose $nM>1$ and $\sup_k M_k/(kM)=nM$. By (1) we must have $t=M$, and along a maximizing sequence the mean of the $a_i$ in the support-minimized optimal frames tends to zero: with $t=M$ the last bound before (1)'s conclusion costs $(nM-1)a_i$ at copy $i$ relative to $nM^2$. We allow constant sequences and use $o(k)$ for a quantity whose ratio to $k$ tends to zero.

**The case $M=1$.** A label of bias one leaves the state supported on a single eigenspace, so every anticommuting label has bias zero. Every distinct commuting label also has bias zero by the one-copy budget. All positive rows then span at most $k$ dimensions, giving ratio one. Hence assume $M<1$. The fixed finite set of label biases gives a strict gap from $M^2$ for all nonsingletons other than pairs with both biases $M$ (longer products are at most $M^3$).

The singletons score only $o(k)$ in total and each other row scores at most $M^2$. Thus $nk-o(k)$ rows are pairs with both biases $M$.

**Counting peak pairs.** Distinct labels of bias $M$ anticommute, as two distinct commuting ones are independent. Draw only the peak pairs as edges between copies. Two parallel edges must have distinct labels at both ends, by independence and commutation. Their two copies then touch no other partner, as any such edge must commute there with both labels. With $d$ peak labels, a parallel group has at most $d$ edges. On the remaining copies all edges at each vertex use the same label, so there are at most as many edges as vertices by independence. Thus $nk-o(k)\le k\max(1,d/2)$, forcing $d\ge2n$ since $n>1$.

**Normal form.** Choose $2n$ peaks. Their binary commutation matrix, identity plus the all-ones matrix, is invertible in even size. Hence they form a basis. Any further positive label must anticommute with every peak, leaving just the sum of these basis vectors as a possibility. Choosing Hermitian representatives and adjusting signs on the basis, the state is
$$
 2^{-n}\left(I+M\sum_{a=1}^{2n}\Gamma_a+r\Gamma_*\right),
 \qquad |r|\le M,\qquad 2nM^2+r^2\le1 ,
$$
up to Clifford conjugation, with $\Gamma_*$ on that sum label. Indeed equal Gram matrices give a symplectic change of basis, lifted by a Clifford, and Pauli conjugation adjusts the basis signs. The traceless part inside parentheses squares to $(2nM^2+r^2)I$, proving the positivity test. Conversely every such state has depth $M$ and attains $nM$ on paired copies. Finite equality forces every row to be a peak pair; parallel groups have at most $2n$ rows by isotropy, so all copies are paired and $k$ is even.
