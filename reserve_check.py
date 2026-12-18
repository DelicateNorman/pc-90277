"""Independent binary elimination with reserve rows and boundary arithmetic."""

from itertools import combinations, product
from fractions import Fraction as Q
from anchor_check import pairs, row, bits, symp


def full(xs):
    basis = {}
    for x in xs:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
        else:
            return False
    return True


def reserve():
    # Each frame contains a central pair and a singleton involving tags.
    # Noncentral rows on the triangle compete for the same tag directions.
    w = {1: 5, 2: 7, 33: 4, 34: 9, 8: 2, 16: 3, 32: 8}
    scale = sum(w.values())
    M = max(
        sum(w[x] for x in g)
        for j in (1, 2, 3)
        for g in combinations(w, j)
        if full(g) and all(not symp(x, y) for x, y in combinations(g, 2))
    )
    zrows = [tuple(32 * int(i in edge) for i in range(3)) for edge in pairs]
    singles = [tuple(32 * int(i == j) for i in range(3)) for j in range(3)]
    witness = [row(p, 0, 0, True) for p in pairs]
    options = [[row(p, s, t) for s, t in product((0, 1), repeat=2)] for p in pairs]
    count = blocked = 0
    for c, h in product(zrows, singles):
        for core in product(*options):
            for extra in options[0]:
                chosen = [*core, extra]
                if not full(map(bits, [*chosen, *witness, c, h])):
                    blocked += 1
                    continue
                assert all(
                    not symp(x, y)
                    for e, f in combinations([*chosen, c, h], 2)
                    for x, y in zip(e, f)
                )
                anchor = max((core[0], extra), key=lambda e: max(w[x] for x in e if x))
                for ends in product(*pairs):
                    singles_added = [
                        e[i] << (6 * i) for e, i in zip((anchor, *core[1:]), ends)
                    ]
                    assert full([*map(bits, [*chosen, c, h]), *singles_added])
                score = sum(
                    w[e[i]] * w[e[j]] for e, (i, j) in zip(chosen, [*pairs, pairs[0]])
                )
                # Common denominator scale^3, with M expressed in integer units.
                reserve_weight = w[32] ** 2 + scale * w[32]
                assert 2 * scale * score <= 3 * M * M * scale - M * reserve_weight
                count += 1
    assert count and blocked
    print(count, "independent reserve configurations;", blocked, "excluded")


def boundary():
    # T>=2 and T/2>=8, after squaring.
    for n, ok in [(511, False), (512, True), (513, True)]:
        assert (Q(n, 2) >= 4 and Q(n, 8) >= 64) == ok
    n = 512
    M = Q(1, 8)
    T = 16
    assert M**2 == Q(8, n) and (M / 2) ** 3 == M / n and T**3 == n / M
    assert Q(3, 4) * n * M**2 < T / 2
    # Exact decomposition on endpoints/interior of the allowed interval.
    c = M / 2
    for i in range(201):
        a = M * i / 200
        assert (a - c) ** 2 * (a + 2 * c) == a**3 - 3 * c * c * a + 2 * c**3
    print("threshold 511/512/513; boundary Holder slack verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    reserve()
    boundary()
