"""Independent check of simultaneous anchors on a triangle of three-qubit copies."""

from itertools import combinations, product


def independent(rows):
    # Explicit subset XOR, separate from the greedy single-copy optimization.
    sums = {0}
    for x in rows:
        if x in sums:
            return False
        sums.update([u ^ x for u in sums])
    return True


def symp(x, y):
    return (((x & 7) & (y >> 3)).bit_count() + ((y & 7) & (x >> 3)).bit_count()) % 2


def commute(e, f):
    return sum(symp(x, y) for x, y in zip(e, f)) % 2 == 0


def bits(e):
    return sum(x << (6 * i) for i, x in enumerate(e))


pairs = [(0, 1), (1, 2), (2, 0)]


def row(ij, s, t, witness=False):
    # X on outgoing port 0 and incoming port 1, with optional Z on
    # the shared third qubit. The witness uses Z on both ports.
    i, j = ij
    e = [0] * 3
    e[i] = (8 if witness else 1) + 32 * s
    e[j] = (16 if witness else 2) + 32 * t
    return tuple(e)


def charges(groups, anchors):
    prefix = [[e[i] for e in anchors if e[i]] for i in range(3)]
    rest = [e for g in groups for e in g if e not in anchors]
    for choices in product(*[[i for i, x in enumerate(e) if x] for e in rest]):
        labels = [part.copy() for part in prefix]
        for i, e in zip(choices, rest):
            labels[i].append(e[i])
        if all(independent(g) for g in labels):
            return labels
    raise AssertionError("no joint charge assignment")


def triangle():
    available = [[row(p, s, t) for s, t in product((0, 1), repeat=2)] for p in pairs]
    witnesses = [row(p, 0, 0, True) for p in pairs]
    patterns = anchors_tested = repeats = failed = 0
    weights = [
        {1: a, 2: b, 33: c, 34: d, 8: 1, 16: 2}
        for a, b, c, d in ((1, 1, 1, 1), (1, 3, 5, 7), (9, 1, 1, 9), (3, 8, 6, 2))
    ]
    bounds = []
    for w in weights:
        bounds.append(
            max(
                sum(w[x] for x in g)
                for m in (1, 2, 3)
                for g in combinations(w, m)
                if independent(g) and all(not symp(i, j) for i, j in combinations(g, 2))
            )
        )
    for masks in product(range(1, 16), repeat=3):
        groups = [
            [e for j, e in enumerate(g) if mask >> j & 1]
            for mask, g in zip(masks, available)
        ]
        rows = sum(groups, [])
        if len(rows) > 6 or not independent(list(map(bits, rows + witnesses))):
            failed += 1
            continue
        assert all(commute(e, f) for e, f in combinations(rows + witnesses, 2))
        assert all(
            not symp(e[i], f[i]) for e, f in combinations(rows, 2) for i in range(3)
        )
        patterns += 1
        repeats += int(
            any(
                len({e[i] for e in g}) < len(g)
                for p, g in zip(pairs, groups)
                for i in p
            )
        )
        for anchors in product(*groups):
            for ends in product(*pairs):
                added = [e[i] << (6 * i) for e, i in zip(anchors, ends)]
                assert independent(list(map(bits, rows)) + added)
                anchors_tested += 1
            charges(groups, anchors)
        for w, M in zip(weights, bounds):
            score = sum(
                w[e[i]] * w[e[j]] for g, (i, j) in zip(groups, pairs) for e in g
            )
            assert 2 * score <= 3 * M * M
            anchor = tuple(
                max(g, key=lambda e: max(w[x] for x in e if x)) for g in groups
            )
            assigned = charges(groups, anchor)
            costs = [sum(w[x] for x in part) for part in assigned]
            assert max(costs) <= M and 2 * score <= sum(x * x for x in costs)
    assert patterns and repeats and failed
    print(
        patterns, "independent cases;", repeats, "with repetitions;", failed, "excluded"
    )
    print(anchors_tested, "augmented lists;", patterns * len(weights), "weighted tests")


def central():
    path = [(1, 1, 0), (0, 1, 1)]
    assert independent([bits(e) for e in path])
    assert commute(*path)
    # Three single-qubit X eigenstates on separate copies, M=1.
    assert 2 * len(path) > 3
    print("central path scores 2 > 3/2; centrality exception necessary")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    triangle()
    central()
