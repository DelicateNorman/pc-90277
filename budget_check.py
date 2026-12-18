"""Exact endpoint certificates for the weighted graph argument."""

from fractions import Fraction as Q
from itertools import combinations, product


def series(x):
    w = (x - 1) / (x + 1)
    s = 2 * sum(w ** (2 * j + 1) / (2 * j + 1) for j in range(32))
    return s, s + 2 * w**65 / (65 * (1 - w * w))


def alternate(x):
    # log(x) = 3 log(2) - log(8/x) for the large arguments.
    # log(y) = sum_{j>=1}(1-1/y)^j/j for y >= 1.
    def log(y):
        w = 1 - 1 / y
        assert 0 <= w < 1
        s = sum(w**j / j for j in range(1, 49))
        return s, s + w**49 / (49 * (1 - w))

    if x <= 2:
        return log(x)
    a, b = log(Q(2))
    u, v = log(8 / x)
    return 3 * a - v, 3 * b - u


def endpoints(log):
    a, b = Q(19099, 100000), Q(191, 1000)
    left = a * log(1 + 1 / a)[0] - 2 * log(1 + a)[1]
    right = b * log(1 + 1 / b)[1] - 2 * log(1 + b)[0]
    upper = 27 * log(1 + b)[1] ** 3 / a**2
    assert left > Q(28, 10**7) and right < -Q(40, 10**7)
    assert upper < Q(1989, 1000) ** 2
    print(
        log.__name__,
        "g bounds in millionths:",
        int(10**6 * left),
        int(10**6 * right),
        "C squared upper (ceiling, millionths):",
        -(-(10**6) * upper // 1),
    )


def graphs():
    # Exact inequality m+1 <= exp(K(A^2 B / p^2)^(1/3)).
    # Check a stronger rational version with K^3 replaced by 3.95,
    # after verifying that K^3>3.95 at the single point z=1/5.
    low = Q(1, 5) * series(Q(6))[0] + series(Q(6, 5))[0]
    assert 25 * low**3 > Q(395, 100)
    n = 5
    pairs = list(combinations(range(n), 2))
    cases = 0
    cap = series(Q(6))[1] ** 3
    for mask in range(1 << len(pairs)):
        edges = [(1 << u) + (1 << v) for u, v in pairs]
        codes = [
            sum(1 << j for j, e in enumerate(edges) if e & s == e)
            for s in range(1, 1 << n)
        ]
        independent = [j + 1 for j, c in enumerate(codes) if not c & mask]
        cliques = [j + 1 for j, c in enumerate(codes) if c & mask == c]
        for vals in product((1, 2), repeat=n):
            # weights x=vals, y=4/vals^2; x^2*y=4 identically.
            A = max(
                sum(v for j, v in enumerate(vals) if s >> j & 1) for s in independent
            )
            B = max(
                sum(4 // (v * v) for j, v in enumerate(vals) if s >> j & 1)
                for s in cliques
            )
            assert cap * 400 < 395 * A * A * B
            cases += 1
    print(cases, "weighted graph tests")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    endpoints(series)
    endpoints(alternate)
    graphs()
