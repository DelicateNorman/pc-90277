"""Independent checks inside every four-qubit maximal commuting space."""

from itertools import combinations, product
from math import prod
from depth_check import optimum, labels


def form(x, y):
    # Swap X and Z positions for a binary dot product.
    dual = ((x & 85) << 1) | ((x & 170) >> 1)
    return (dual & y).bit_count() % 2


def spaces():
    data = {frozenset([0])}
    for step in range(4):
        after = set()
        for space in data:
            for v in range(1, 256):
                if v not in space and all(not form(v, w) for w in space):
                    after.add(space.union(v ^ w for w in space))
        data = after
        assert all(len(s) == 2 ** (step + 1) for s in data)
    assert len(data) == prod(2**j + 1 for j in range(1, 5))
    return data


def check(lags, n, bias, unit):
    k = 4 // n
    t = max(bias.values())
    w = {x: bias.get(x, 0) for x in range(4**n)}
    w[0] = unit
    row = {
        v: tuple(v >> (2 * n * i) & (4**n - 1) for i in range(k)) for v in range(1, 256)
    }
    score = {v: prod(w[x] for x in r) for v, r in row.items()}
    support = {v: tuple(i for i, x in enumerate(r) if x) for v, r in row.items()}
    # Optimize one copy over all admissible lists of length n=1 or n=2.
    M = max(
        sum(w[x] for x in xs)
        for xs in combinations(range(1, 4**n), n)
        if all(not form(u, v) for u, v in combinations(xs, 2))
    )
    key = {v: (-score[v], len(support[v]), v) for v in row}
    best = mixed = long = 0
    for lag in lags:
        # Greedy basis inside a FIXED commuting space. Primary score
        # descending, secondary support ascending, including zero scores.
        R = []
        span = {0}
        for v in sorted(lag - {0}, key=key.get):
            if v not in span:
                R.append(v)
                span |= {v ^ u for u in span}
        assert len(R) == 4
        singles = [[row[v][i] for v in R if support[v] == (i,)] for i in range(k)]
        rest = [v for v in R if len(support[v]) > 1]
        a = [sum(w[x] for x in xs) for xs in singles]
        mixed += int(0 < len(rest) < 4)
        long += int(any(len(support[v]) >= 3 for v in R))
        for v in rest:
            for i in support[v]:
                assert row[v][i] not in singles[i]
                assert w[row[v][i]] + a[i] <= M
        # Instead of integrating thresholds, find a simultaneous feasible
        # placement in the available slots by exhaustive enumeration.
        assert any(
            all(c.count(i) + len(singles[i]) <= n for i in range(k))
            for c in product(*(support[v] for v in rest))
        )
        value = sum(score[v] for v in R)
        capacity = sum((n - len(xs)) * t * min(t, M - ai) for xs, ai in zip(singles, a))
        assert value <= sum(a) * unit ** (k - 1) + capacity * unit ** (k - 2)
        assert value <= k * (M * unit + t * max(0, n * t - unit)) * unit ** (k - 2)
        best = max(best, value)
    assert mixed and (k < 3 or long)
    other, _ = optimum(n, k, bias, unit)
    assert other * unit**k == best
    print(
        "n",
        n,
        "t",
        t,
        "M",
        M,
        "unit",
        unit,
        "mixed",
        mixed,
        "long",
        long,
        "best",
        other,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    lags = spaces()
    print(len(lags), "maximal isotropic subspaces")
    for n, w, u in [
        (1, {1: 3, 2: 4, 3: 12}, 13),
        (1, {1: 1}, 1),
        (2, dict.fromkeys(labels(2), 1), 2),
        (2, {1: 3, 2: 4, 4: 2, 8: 5, 5: 1, 6: 2}, 17),
        (2, {1: 3, 2: 4, 4: 5, 5: 3, 6: 4}, 5),
    ]:
        check(lags, n, w, u)
