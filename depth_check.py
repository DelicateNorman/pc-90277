"""Finite controls for support capacity and for the excess inequality."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def excess():
    # All simple subgraphs on 2+2 labelled vertices, all weights in twelfths.
    # Direct evaluation, without the split into one- and two-charge cases.
    B = 12
    edges = [(0, 2), (0, 3), (1, 2), (1, 3)]
    total = tight = repeated = 0
    for mask in range(1, 16):
        es = [e for j, e in enumerate(edges) if mask >> j & 1]
        used = set(sum(es, ()))
        adj = {i: [a + b - i for a, b in es if i in (a, b)] for i in used}
        for w in product(*(range(B + 1) if i in used else [0] for i in range(4))):
            if any(sum(w[u] for u in row) > B for row in adj.values()):
                continue
            costs = [max(0, 3 * w[a] * w[b] - B * B) for a, b in es]
            cap = sum(x**3 for x in w if 2 * x > B)
            assert sum(costs) * B <= cap
            total += 1
            tight += int(0 < sum(costs) * B == cap)
            repeated += int(
                any(sum(c > 0 for c, e in zip(costs, es) if i in e) > 1 for i in used)
            )
    assert tight and repeated
    print(
        total,
        "weighted graphs;",
        tight,
        "positive equalities;",
        repeated,
        "repeated active endpoints",
    )
    # A high vertex with two half-size neighbours forces the 1/3 baseline
    # for a bound with coefficient (1-baseline)/2 on high cubes.
    for base in (Q(1, 4), Q(1, 3)):
        assert (2 * (Q(1, 2) - base) > (1 - base) / 2) == (base < Q(1, 3))
    # With weights all one, two edges sharing one end break (2).
    assert 2 * (3 - 1) > 3
    print("controls: lowering baseline or dropping opposite-sum constraint fails")


def labels(n):
    # Interleaved X,Z bits. Index 3 is Y, 0 is identity.
    return [
        ((1 << (2 * j)) - 1) // 3 * 2 + (p << (2 * j)) for j in range(n) for p in (1, 3)
    ]


def commutes(a, b):
    odd = 0
    while a and b:
        x, y = a & 3, b & 3
        odd ^= int(x != 0 and y != 0 and x != y)
        a >>= 2
        b >>= 2
    return not odd


def optimum(n, k, bias, scale):
    # Enumerate all positive words. Raw Pauli commutators, including any
    # extra label. Use explicit XOR closures, no singleton reductions.
    candidates = [
        (
            prod(bias.get(x, scale) for x in w),
            sum(v << (2 * n * i) for i, v in enumerate(w)),
        )
        for w in product([0, *bias], repeat=k)
        if any(w)
    ]
    candidates.sort(reverse=True)
    best = visits = 0

    def search(rows, span, score, slots):
        nonlocal best, visits
        best = max(best, score)
        visits += 1
        for j, (v, x) in enumerate(rows):
            if score + min(slots, len(rows) - j) * v <= best:
                break
            if x not in span:
                search(
                    [(w, y) for w, y in rows[j + 1 :] if commutes(x, y)],
                    span | {x ^ u for u in span},
                    score + v,
                    slots - 1,
                )

    search(candidates, {0}, 0, n * k)
    return Q(best, scale**k), visits


def examples():
    tests = visits = 0
    for n, p, q, r in [
        (3, 1, 3, 0),
        (3, 3, 8, 0),
        (3, 3, 8, 1),
        (3, 3, 8, 3),
        (4, 1, 3, 1),
        (4, 1, 4, 1),
    ]:
        basis = labels(n)
        extra = 0
        span = {0}
        for v in basis:
            extra ^= v
            span |= {x ^ v for x in span}
        assert len(span) == 4**n
        assert [x for x in span if all(not commutes(x, u) for u in basis)] == [extra]
        assert all(not commutes(x, y) for x, y in combinations(basis, 2))
        for drop in [0, 1]:
            bias = dict.fromkeys(basis, p)
            if r:
                bias[extra] = r
            if drop:
                bias.pop(basis[-1])
                if r == p:
                    bias.pop(basis[-2])
            assert sum(v * v for v in bias.values()) <= q * q
            t = Q(p, q)
            one, v1 = optimum(n, 1, bias, q)
            two, v2 = optimum(n, 2, bias, q)
            assert one == t
            ratio = two / (2 * one)
            assert 1 <= ratio <= max(1, n * t)
            assert (ratio == max(1, n * t)) == (not drop or n * t <= 1)
            visits += v1 + v2
            tests += 1
    print(tests, "Pauli peak cases at one and two copies;", visits, "search nodes")
    # Equal largest bias need not give equal activation. The commuting
    # example is a tensor product of three polarized Z states.
    for p, q in [(1, 3), (3, 8), (1, 1)]:
        n = 3
        bias = {
            sum(2 << (2 * i) for i in group): p**d * q ** (n - d)
            for d in range(1, n + 1)
            for group in combinations(range(n), d)
        }
        one, _ = optimum(n, 1, bias, q**n)
        two, _ = optimum(n, 2, bias, q**n)
        assert two == 2 * one == 6 * Q(p, q)
    print("three commuting product states: no gain even above the bias threshold")


def endpoints():
    for n in (17, 18, 19):
        assert (Q(2, n) <= Q(1, 9)) == (n >= 18)
    for T in (3, 4, 10, 29):
        n = 2 * T * T
        for j in range(100, 201):
            s = Q(j, 100)
            M = s / (2 * T)
            assert M**3 <= M**2 / 3
            assert 1 - M / 3 - 1 / (3 * M) < 0
            c = n * M / 3 + 1 / (3 * M)
            assert T - c == T * (2 - s) * (s - 1) / (3 * s) >= 0
            assert (c == T) == (j in (100, 200))
            if j == 200:
                assert 1 / (M * M) == n // 2 < n
    print(
        "thresholds 17/18/19; slope and both equality endpoints on 404 rational samples"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    excess()
    examples()
    endpoints()
