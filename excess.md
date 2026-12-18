# Charging only the excess

For the rest of the proof take $n\ge18$ and $1\le s\le2$. Regard noncentral support-two rows as edges between incidences $(i,v)$, with $i$ a copy and $v$ its label. Normalize a label to $x=b(v)/M$. By noncentrality there is a support-two witness anticommuting with $v$ at $i$. Every edge at this incidence must have the same other copy as the witness to cancel the sign. The witness commutes locally with all assigned reserve labels, so $v$ lies outside their span. Since $v$ commutes with them, $x\le1-z_i$.

The opposite labels at this incidence commute pairwise and are independent: an even dependence contradicts independence of the frame, and an odd one puts the singleton $(i,v)$ in the frame span, contradicting the witness. Thus the **sum of opposite normalized biases is at most one**, even with repetitions at this end. See also the [proposal's pair lemma](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective/pair.md).

## A cubic inequality

Call an incidence high if $x>1/2$. Write $J_i$ for the distinct high labels used on edges at $i$. We claim
$$
 \sum_{\text{edges }xy}(xy-1/3)_+
 \le\frac13\sum_i\sum_{v\in J_i}(b(v)/M)^3. \tag{2}
$$
Keep only edges with $xy>1/3$. Each has a high end, each incidence has degree at most two, and the edges between high ends are a matching. Charge as follows:

* For a high-high edge alone at both ends, $3xy\le 1+x^3+y^3$ by arithmetic-geometric means.
* There cannot be another kept edge at **each** end of a high-high edge: that would require $x(1-y),y(1-x)>1/3$, whereas their product is at most $1/16$. If there is a second edge at $x$, its opposite end is low. Charge both edges to $x$. Their combined excess is at most $x-2/3\le x^3/3$ since $x^3-3x+2=(1-x)^2(x+2)$.
* A remaining high incidence has only low partners. Two edges obey the same combined bound. One costs at most $x/2-1/3\le x^3/3$ since $2x^3-3x+2=x^3+(1-x)^2(x+2)$.

No high incidence pays twice; low incidences pay nothing even if shared.

Distinct high labels at a copy anticommute: otherwise two independent commuting labels would already exceed $M$. The squared biases of any anticommuting list sum to at most one: the linear combination with coefficients the signed expectations squares to that sum times identity, while its expectation equals the sum. Thus
$$
 \sum_{v\in J_i}(b(v)/M)^3\le(1-z_i)/M^2. \tag{3}
$$
