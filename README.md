# Bounds and restricted equality for collective Clifford gain

[Five-page depth proof](depth.pdf) · [Checks](depth-checks.md) · [Output](depth_output.txt) · [Development](depth-log.md) · [Timed extracts](depth-trace.jsonl)

**Maximum bias and depth.** Write $t$ for the largest nonidentity Pauli bias and $M$ for the single-copy depth. The [support count](threshold.md) gives
$$
 \frac{M_k}{kM}\le1+\frac{t}{M}(nt-1)_+\le\max(1,nM).
$$
Thus $t\le1/n$ prevents activation, a sharp universal threshold for $n>2$. The last bound is exact at every prescribed $0<M\le1/\sqrt{2n}$. See [all maximizers](peak.md), including a possible extra Pauli coefficient.

**No cover assumption at low depth.** For $n\ge18$ the supremum over $0<M\le\sqrt{2/n}$ and all copy counts is $\sqrt{n/2}$, attained only by the flat anticommuting state up to Clifford conjugation, with even counts for finite equality. [Statement](depth.md) · [Cubic estimate](excess.md) · [Endpoint analysis](depth-endpoints.md).

## General bound and local square inclusion

[Nine-page proof](budget.pdf) · [Check scope](budget-checks.md) · [Output](budget_output.txt) · [New log](budget-log.md) · [Timed extracts](budget-trace.jsonl)

**General estimate.** For the ratio in [PC-90277](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695), the limsup of $R_n(\log n)^{3/2}/n$ is below 1.989. The proof gives a finite sum bound too. The unrestricted square-root question is open here.

**Restricted exact optimum.** Suppose that for every list of up to $2n$ nonidentity Pauli labels, one can sample a commuting subset so that each listed label is included with probability at least its squared bias. The distribution may depend on the list. For every $n\ge512$ the exact supremum for this class is $\sqrt{n/2}$. Even after taking a supremum over copy counts, only the flat anticommuting state and its Clifford images attain it. The optimizing finite copy counts are precisely the even ones. The restriction strictly extends the earlier sufficient top-weight hypothesis, but a 24-label example rules out automatic satisfaction.

* [Second proof](budget.md): [weighted recursion](recursion.md) and [constant](constant.md).
* [Cover transfer](transfer.md), [independent anchors](anchor.md), [pair estimate](pair-budget.md) and [exact optimum](sharp.md).
* [Limiting argument](limit.md) and [classification of equality](equality.md).

## Earlier estimate and alternative method

[Question #2695](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695) · [Five-page proof](proof.pdf) · [Finite checks](checks.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Timed activity](trace.jsonl)

**Partial result.** For $n$ qubits per copy the worst-case ratio of the depth obtainable jointly per copy to the best one-copy depth is $O(n/(\log n)^{3/2})$. This is uniform in both the state and the copy count. With bounded single-copy depth the bound becomes $O(n(\log\log n/\log n)^2)$. Neither determines whether the sharp scale is $\sqrt{n/2}$.

1. [Clifford model](result.md) and [coloring with dependent labels](color.md). Bound the number of classes by branching at a pivot, using an orthogonal quotient for the commuting branch.
2. [Sampling](sample.md). A random commuting set can preserve all the factors of a product with probability controlled by the product, even when many biases approach one.
3. [Application to words](words.md) and [rates](rates.md). For each copy, use a single random choice shared by all words. Global commutation then forces local commutation on the assigned copy.

The formulation follows [Kerzner et al.](https://arxiv.org/abs/2611.35309v1) and [our earlier notes](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/a0d7de0ea5dc01f89f65b7e3450acc5d782c374f/collective). For a different question about coloring without a depth constraint see [Stempin, Llorens and Huber](https://arxiv.org/abs/2608.20113v1).

From this folder use Python 3.12.3 with assertions on, standard library only:

~~~sh
python3 -B color_check.py
python3 -B sample_check.py
python3 -B words_check.py
python3 -B budget_check.py
python3 -B anchor_check.py
python3 -B reserve_check.py
python3 -B depth_check.py
python3 -B space_check.py
~~~

To rebuild the PDFs use **python3 -B render.py**, **python3 -B render.py --budget** and **python3 -B render.py --depth** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, testing and writing. Original text and data CC BY 4.0; original code Apache-2.0.
