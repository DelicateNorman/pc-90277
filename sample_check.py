"""Enumerate the sampling distribution exactly for product states."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from color_check import coloring, anti


def law(b):
    # b contains squared biases. Group the infinite tail, which keeps
    # exactly the unit-bias labels after the final breakpoint.
    chosen = Counter()
    chosen[frozenset(i for i in b if b[i] > Q(1, 2))] += Q(3, 4)
    x = Q(1, 4)
    while any(0 < y <= 2 * x or 1 - x < y < 1 for y in b.values()):
        colors = coloring(sum(1 << (i - 1) for i in b if b[i] >= x)) or [[]]
        for c in colors:
            moderate = {i for i in c if x < b[i] <= 2 * x}
            strong = {i for i in b if b[i] > 1 - x}
            chosen[frozenset(moderate | strong)] += x / (2 * len(colors))
        x /= 2
    chosen[frozenset(i for i in b if b[i] == 1)] += x
    assert sum(chosen.values()) == 1
    for c in chosen:
        assert all(not anti(i, j) for i, j in combinations(c, 2))
    for i, y in b.items():
        prob = sum(p for c, p in chosen.items() if i in c)
        if y > Q(1, 2):
            assert prob >= y
        elif y:
            x = Q(1, 4)
            while y <= x:
                x /= 2
            m = len(coloring(sum(1 << (j - 1) for j in b if b[j] >= x)))
            assert prob >= y**3 / m
    return chosen


def run():
    states = [(Q(1, 2), Q(1, 2), 0), (1, 0, 0), (Q(4, 9), Q(4, 9), Q(1, 9))]
    for d in range(2, 14):
        states.append((1 - Q(1, 2**d), Q(1, 2**d), 0))
    count = 0
    for left, right in product(states, repeat=2):
        x = (1,) + left
        y = (1,) + right
        weights = {
            i: x[(i & 1) + ((i >> 1) & 2)] * y[((i >> 1) & 1) + ((i >> 2) & 2)]
            for i in range(1, 16)
        }
        count += len(law(weights))
    print(len(states) ** 2, "product states;", count, "weighted outcomes")
    assert anti(1, 4)
    print("two squared biases 1/2 on labels 1 and 4: common strong set invalid")
    # Two-qubit state with nonzero X,Z expectations 1/3 on the first
    # qubit and 2/3 on the second. The globally commuting words below
    # have independent, locally anticommuting low labels in the first copy.
    ex = (1, Q(1, 3), Q(1, 3), 0)
    ey = (1, Q(2, 3), Q(2, 3), 0)
    b = {
        i: ex[(i & 1) + ((i >> 1) & 2)] * ey[((i >> 1) & 1) + ((i >> 2) & 2)]
        for i in range(1, 16)
    }
    words = [(1, 2), (4, 8)]
    assert anti(1, 4) == anti(2, 8) == 1
    assert all(b[i] < Q(2, 5) and b[i] * b[j] > Q(4, 25) for i, j in words)
    sets = law({i: v * v for i, v in b.items()})
    assert all(sum(j in c for i, j in words) <= 1 for c in sets)
    assert all(any(j in c for c in sets) for i, j in words)
    print("low pair: separate choices can keep both; a shared choice never does")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    run()
