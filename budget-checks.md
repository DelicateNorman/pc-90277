# Checks for the second proof

[Recorded results](budget_output.txt) and [reproduction commands](README.md). Python 3.12.3 with assertions on; the arguments do not depend on the finite graph searches.

## Weighted recursion

[Constant certificate](budget_check.py). Two series with rational tail bounds enclose the logarithms. The first is the series on p. 3. The second reduces large arguments via $3\log 2-\log(8/x)$ and integrates $1/(1-w)$ with $w=1-1/x$ for the small arguments. Both give $g(a)>2.8\cdot10^{-6}$, $g(b)<-4\cdot10^{-6}$ and $C_*^2<3.952909$. Separately, enumerate every graph on five labeled vertices and every assignment of weights $(x,y)=(1,4)$ or $(2,1)$. Directly maximize the two budgets by subset enumeration. Use $K^3>3.95$ (test $z=1/5$) and verify the cubed bound even with this smaller constant.

## Shared local directions

[Anchor test](anchor_check.py). On a triangle of copies give each copy two port qubits and one tag qubit. An outgoing row uses X on the first port and an incoming row X on the second, each with an optional Z on the tag. On each pair select any nonempty subset of its four tag patterns, with a ZZ witness on the ports. Exhaust all $15^3$ selections. Check independence by explicit subset XOR, and global and local commutations by direct binary products. Of 1,424 independent cases, 1,216 have repeated projections. Try each anchor row and either endpoint in every pair simultaneously; enumerate local assignments without appealing to the determinant proof. For four weight tables check the actual charged sums against local commuting maxima. Weights can be scaled by a common small factor to give a physical state: take the identity plus the indicated Pauli terms with sum of absolute coefficients at most one, and normalize. A path on three X eigenstates falsifies (6) if central rows are treated as noncentral.

[Reserve and endpoint checks](reserve_check.py). Add one central pair and one singleton on the shared tags. Test independence, including added singletons, this time by elimination. Scale the biases by the sum of the weights and include the actual reserve score. Check 511, 512 and 513 against the two conditions in (8), and the boundary slack formula at $M=1/8$. Failure of the sufficient condition at 511 implies no failure of the desired inequality.

The [earlier 24-label certificate](https://github.com/DelicateNorman/pc-90154/tree/a4384ee604ea21688873ac57fbeb48a6e3f7ba6d) is used only to exhibit states outside the local square hypothesis, not to prove a universal bound.
