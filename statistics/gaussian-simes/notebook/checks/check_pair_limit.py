"""Certified finite calculation for Note 427, using Arb via python-flint."""
from flint import arb, ctx
from math import comb

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ctx.prec = 160
alpha = arb(1) / 20
a = arb(1) / 2   # sqrt of the limiting scaled gap 1/4


def normal(x):
    return (-x/arb(2).sqrt()).erfc() / 2


def both(i, j):
    """Intensity divided by alpha for first rank <=i and second <=j."""
    if not i or not j:
        return arb(0)
    if i >= j:
        return j * normal(-a)
    v = (arb(i)/j).log() / (2*a)
    return i * (normal(a) - normal(a + v)) + j * normal(v - a)


def reject(n):
    single = [alpha * (normal(a) - both(i, n) + both(i-1, n))
              for i in range(1, n+1)]
    pairs = [[alpha * (both(i, j) - both(i-1, j) - both(i, j-1)
                       + both(i-1, j-1)) if i <= j else arb(0)
              for j in range(1, n+1)] for i in range(1, n+1)]
    rate = alpha*n*normal(a)
    assert (sum(single)+sum(map(sum, pairs))-rate).contains(0)
    for i in range(n):
        assert single[i] > 0 and all(pairs[i][j] > 0 for j in range(i,n))
        assert (single[i]+sum(pairs[i])+sum(row[i] for row in pairs)-alpha).contains(0)
    # Increasing lexicographic order. Every decrement has already appeared.
    coeff = {(0,)*n: arb(1)}
    def prefixes(v, used):
        if len(v) == n:
            if used:
                i = next(j for j, x in enumerate(v) if x)
                w = v[:i] + (v[i]-1,) + v[i+1:]
                c = single[i]*coeff[w]
                for j in range(i,n):
                    if w[j]:
                        u = w[:j] + (w[j]-1,) + w[j+1:]
                        c += (2 if i == j else 1)*pairs[i][j]*coeff[u]
                coeff[v] = c/v[i]
            return
        for x in range(len(v)-used+1):
            prefixes(v+(x,), used+x)
    prefixes((), 0)
    assert len(coeff) == comb(2*n, n)//(n+1)
    return 1-(-rate).exp()*sum(coeff.values()), len(coeff)


def describe(x, n):
    scale = 10**n
    a0 = int((x*scale).floor().unique_fmpz())
    assert (x*scale > a0) and (x*scale < a0+1)
    return f"(0.{a0:0{n}d}, 0.{a0+1:0{n}d})"


if __name__ == "__main__":
    assert (reject(1)[0] - (1-(-alpha*normal(a)).exp())).contains(0)
    n = 12
    f, count = reject(n)
    print("admissible count vectors:", count)
    print("first 12 ranks:", describe(f,14))
    ratio = (alpha*(4*(2*normal(a)-1) + 24*normal(-a))).exp()/5
    assert 25*alpha*(n+1)*normal(-a) > 5 and ratio < 1
    atom = 5**5 * arb(-5).exp() / 120
    bound = (5*atom/4)*ratio**(n+1)/(1-ratio)
    print("tail bound:", describe(bound,14))
    print("sum:", describe(f+bound,14))
    print("Finite coefficient and tail calculations only. The limit theorem needs independent review.")
