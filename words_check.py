"""Inspect all full three-copy single-qubit frames and every valid assignment."""

from itertools import product, combinations
from fractions import Fraction as Q
from math import prod


def comm(v, w):
    return sum(bool(i and j and i != j) for i, j in zip(v, w)) % 2 == 0


def labels(i):
    return tuple(i >> (2 * j) & 3 for j in range(3))


def frames():
    for x, y, z in combinations(range(1, 64), 3):
        if x ^ y == z:
            continue
        rows = list(map(labels, (x, y, z)))
        if all(comm(i, j) for i, j in combinations(rows, 2)):
            yield rows


def audit():
    # Pure state with Bloch vector (1,2,2)/3, rational threshold h=2/5.
    b = [1, Q(1, 3), Q(2, 3), Q(2, 3)]
    h = Q(2, 5)
    count = trials = raw_fail = 0
    for frame in frames():
        count += 1
        good = [w for w in frame if w.count(0) <= 1 and prod(b[i] for i in w) >= h * h]
        valid = 0
        for a in product(range(3), repeat=len(good)):
            if any(w[i] == 0 for w, i in zip(good, a)):
                continue
            assigned = [[w for w, i in zip(good, a) if i == j] for j in range(3)]
            # Local independence on one qubit: at most two distinct nonzero labels.
            if any(
                len(g) > 2 or len({w[j] for w in g}) < len(g)
                for j, g in enumerate(assigned)
            ):
                continue
            valid += 1
            for j, group in enumerate(assigned):
                low = [w for w in group if b[w[j]] < h]
                assert all(
                    prod(b[v] for i, v in enumerate(w) if i != j) > h for w in low
                )
                # For a nontrivial test inspect also the whole group; two low
                # factors at j in this particular state would be the same label.
                if len(group) < 2:
                    continue
                raw_fail += 1
                rest = [i for i in range(3) if i != j]
                for picks in product(range(4), repeat=2):
                    survivors = [
                        w
                        for w in group
                        if all(w[i] in (0, u) for i, u in zip(rest, picks))
                    ]
                    assert len(survivors) <= 1
                    trials += 1
        assert valid
    assert count == 3780 and raw_fail
    print(
        count,
        "frames;",
        raw_fail,
        "noncommuting assigned pairs;",
        trials,
        "common choices",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    audit()
