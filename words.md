# Applying the cover to a Clifford frame

Choose $0<p<1$ and set $h=\sqrt{pM}$. If $h>\min(1,M)$, every word with at least two factors has weight below $pM$, giving $M_k/(kM)\le1+np$ since singleton words score at most $kM$. In the remaining case $p\le h\le1$ we prove
$$
 \frac{M_k}{kM}\le 1+np+e^{T(h)}+h^{-6}e^{3T(h)}. \tag{1}
$$

Take any admissible frame. Set aside the singleton words. Among the others, weights below $pM$ contribute in total at most $kn pM$. To each remaining word assign one nonzero factor so that in each copy all assigned labels are linearly independent. To see this, take a full row-rank square minor of the binary word matrix. Group the selected columns by copy and expand its determinant by those groups. Some partition of the rows gives a nonzero product of square minors. Use the corresponding copy for each row. This is the assignment from [the proposal](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/orbit.md).

**High assigned bias.** If the assigned label has bias at least $h$, group it by copy and by its color in $S_h$. Each group is independent and commuting in one copy, so its assigned biases sum to at most $M$. Each word weighs at most its assigned bias. The total contribution is at most $kM e^{T(h)}$.

**Low assigned bias.** If the assigned bias is below $h$, the other factors of the word have product greater than $pM/h=h$. Make one independent choice of the random commuting set at each copy, shared by all words. Keep each low-assigned word when all its nonzero **unassigned** factors lie in their respective chosen sets. By the product lemma this has probability at least $h^6e^{-3T(h)}$ per word.

In each copy $i$, the surviving words assigned to $i$ have independent local labels there. They also commute there: for every pair, all the other copies have zero local commutator by construction, and the total commutator vanishes. Thus their weights sum to at most $M$. The surviving weight over all copies is at most $kM$ in every outcome. Take expectations and divide by the lower bound on the retention probability. This proves (1). Survival events need not be independent across words.
