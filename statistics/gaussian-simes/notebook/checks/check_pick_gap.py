"""Finite checks for Notes 512–518 and 520. None checks a probability limit."""
from flint import arb, ctx
from itertools import permutations, product
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 192


def invisible():
    def z(k):
        return arb(2).sqrt() * (1-arb(k)/1000).erfinv()

    C, D, H, b, a = map(z, (245, 490, 10, 255, 500))
    c = arb(94)/100
    s = (1-c*c).sqrt()
    err = arb(1)/100
    assert C*(1/c**2+1/s**2).sqrt() < 4
    assert C/c+err < H
    assert b > D
    assert (C+D)/(2*c)+err < b
    assert a/c-err > a
    assert (C-a)/(2*c)+err < a
    assert abs(2*c*c-1) < arb(95)/100
    assert c+arb(1)/1000 < arb(95)/100
    assert C/c < 2
    print("512: 9 strict interval comparisons passed (192 bits)")

    c = arb(82)/100
    m = (C+D)/(2*c)
    h = arb(1)/100
    assert C/c < 2
    assert C/c+arb(24)/1000 < H
    assert m+arb(2)/1000 < b
    assert m+arb(24)/1000 < z(246)
    assert a/c > a+arb(24)/1000
    assert (C-a)/(2*c) < a-arb(24)/1000
    assert C-arb(1)/1000 > b
    assert (C+D-arb(2)/1000)/(2*c)-2*h*h+arb(13)/1000 > b
    assert arb(1)/1000+2*h**4 < arb(2)/1000
    assert arb(22)/1000+2*h*h < arb(24)/1000
    assert h*h+2*h**4 < arb(2)/1000
    print("520: 11 strict interval comparisons passed (192 bits)")


def check_scores():
    # Direct subset maximum versus prefixes, and the strict open
    # boxes in 517 with both fixed and data-dependent margins.
    n = 3
    w = (2, 3, 5)
    orders = list(permutations(range(n)))
    subsets = [tuple(i for i in range(n) if mask >> i & 1)
               for mask in range(1, 1 << n)]
    sums = [sum(w[i] for i in group) for group in subsets]
    prefixes = {order: [sum(w[i] for i in order[:l+1])
                        for l in range(n)] for order in orders}
    scores = {}
    for p in product(range(15), repeat=n):
        # Weight units of 1/10, alpha=1/2 and p in units of 1/20.
        score = max(t-max(p[i] for i in group)
                    for group, t in zip(subsets, sums))
        order = tuple(sorted(range(n), key=p.__getitem__))
        assert score == max(t-p[i] for i, t in zip(order, prefixes[order]))
        for margin in (0, 1, 2, 3, 4):
            boxed = any(all(p[i] > t+margin for i, t in zip(o, prefixes[o]))
                        for o in orders)
            assert boxed == (score < -margin)
        scores[p] = score
    print("517:", len(scores), "subset scores and", 5*len(scores),
          "strict box comparisons passed")

    # Three groups with two members each.  The first has a rare member.
    choices = list(product((0, 1), repeat=n))
    masses = (1, 2, 3)
    ticks = [((1, 2), (2, 4), (4, 6)), ((5, 8), (8, 9), (9, 12)),
             ((1, 3), (7, 10), (8, 14)), ((3, 6), (4, 7), (11, 14))]
    probs = {}
    for c in choices:
        num = 1
        for i in range(n):
            num *= masses[i] if c[i] == 0 else 8-masses[i]
        probs[c] = Q(num, 512)
    assert sum(probs.values()) == 1
    count = 0
    for levels in ticks:
        for flips in choices:
            vals = {c: tuple(levels[i][c[i] ^ flips[i]] for i in range(n))
                    for c in choices}
            f = sum(probs[c] for c in choices if scores[vals[c]] < 0)
            margin = 2*f
            different = sum(probs[c]*probs[o] for c in choices for o in choices
                            if (scores[vals[c]] < 0) != (scores[vals[o]] < 0))
            assert different == 2*f*(1-f)
            for p in vals.values():
                boxed = any(all(p[i] > t+margin for i, t in zip(o, prefixes[o]))
                            for o in orders)
                assert boxed == (scores[p] < -margin)
                count += 1
    print("513/517: 32 disagreement identities and", count,
          "data-dependent box comparisons passed")


if __name__ == "__main__":
    invisible()
    check_scores()
