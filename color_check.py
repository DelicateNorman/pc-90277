"""All two-qubit label sets. Quotients by commuting pivots, with exact checks."""

from functools import cache
from itertools import combinations
from math import comb


def anti(a, b):
    return ((a & 3) & (b >> 2)).bit_count() % 2 ^ ((b & 3) & (a >> 2)).bit_count() % 2


def bits(s):
    while s:
        i = s & -s
        yield i.bit_length()
        s ^= i


adj = {i: sum(1 << (j - 1) for j in range(1, 16) if anti(i, j)) for i in range(1, 16)}


@cache
def clique(s):
    if not s:
        return 0
    i = next(bits(s))
    return max(1 + clique(s & adj[i]), clique(s ^ (1 << (i - 1))))


@cache
def rank(s):
    # In four symplectic dimensions any two distinct commuting
    # nonzero vectors suffice, while a totally isotropic triple has rank <=2.
    if not s:
        return 0
    return 2 if any(not anti(i, j) for i, j in combinations(bits(s), 2)) else 1


def coloring(s):
    labels = list(bits(s))
    output = []

    def split(xs, kernel, a, d):
        if not xs:
            return
        if not a or not d:
            raise AssertionError("image exceeded its budgets")
        pivot = xs[0]
        enlarged = kernel | {pivot ^ v for v in kernel}
        side = [x for x in xs if anti(pivot, x)]
        parallel = [x for x in xs if not anti(pivot, x) and x not in enlarged]
        zero = [x for x in xs if x in enlarged]
        start = len(output)
        # Keep identical images as parallel copies in the recursion.
        split(parallel, enlarged, a - 1, d)
        if len(output) == start:
            output.append([])
        output[start].extend(zero)
        split(side, kernel, a, d - 1)

    split(labels, {0}, rank(s), clique(s))
    return output


def audit():
    peak = dependent = 0
    for s in range(1, 1 << 15):
        colors = coloring(s)
        assert sorted(sum(colors, [])) == list(bits(s))
        assert all(not anti(i, j) for c in colors for i, j in combinations(c, 2))
        assert len(colors) <= comb(rank(s) + clique(s), rank(s))
        if any(len(c) > rank(s) for c in colors):
            dependent += 1
        peak = max(peak, len(colors))
    assert dependent and clique((1 << 15) - 1) == 5
    print("32767 subsets; largest output", peak, "dependent class occurs in", dependent)
    # A pivot cannot simply be removed without quotienting.
    assert not anti(1, 2) and rank(7) == rank(6) == 2
    print("deleting pivot 1 from {1,2,3} leaves commuting rank 2")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    audit()
