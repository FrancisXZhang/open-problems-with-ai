"""Exact finite checks for the block event and Hermite identities."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

# Three blocks with sizes 3, 2 and 1.
group = (0,0,0,1,1,2)
m = len(group)
edges = [(i,j) for i in range(m) for j in range(i) if group[i] != group[j]]
coef = {(i,j): (-1)**(i+j)*(1+(2*i+j)%3) for i,j in edges}
# Entries in the covariance perturbation have denominator 128.
# In degree 2*n the code multiplies unnormalized moments by 128**n.
assert max(sum(abs(x) for e,x in coef.items() if i in e) for i in range(m)) <= 16


def support(d):
    return frozenset(group[i] for i,x in enumerate(d) if x)


def generator(n):
    # Expand a power of the quadratic polynomial as multisets of edges.
    out = {}
    for comb in combinations_with_replacement(edges,n):
        d = tuple(sum(i in e for e in comb) for i in range(m))
        coeff = F(prod(coef[e] for e in comb),
                  prod(factorial(comb.count(e)) for e in set(comb)))
        out[d] = out.get(d,0)+coeff*prod(factorial(x) for x in d)
    return out


def hermite():
    tables = [generator(n) for n in range(6)]
    total = lower = odd = 0
    for n in range(2,6):
        for d,moment in tables[n].items():
            if any(sum(x for x,g in zip(d,group) if g == a)%2 for a in range(3)):
                continue
            S = support(d)
            assert 2 <= len(S) <= n
            odd += int(any(x%2 for x in d))
            value = 0
            for e,f in product(edges,repeat=2):
                d1 = tuple(x-(i in e)-(i in f) for i,x in enumerate(d))
                if min(d1) < 0:
                    continue
                assert S == support(d1) | {group[i] for i in e}
                fac = prod(factorial(x)//factorial(y) for x,y in zip(d,d1))
                value += coef[e]*coef[f]*fac*tables[n-2].get(d1,0)
                lower += 1
            assert n*(n-1)*moment == value
            total += 1
    assert odd > 0
    print("Hermite coefficients, with odd coordinate degrees, ordered edge removals:",
          total,odd,lower)


def events():
    weights = (1,1,2,1,2,1)
    sets = range(1 << 3)
    coords = {S:tuple(i for i,g in enumerate(group) if S & (1 << g)) for S in sets}
    J = [S for S in sets if S.bit_count() >= 2]
    full = 7

    @lru_cache(None)
    def success(I,p):
        # Direct enumeration of the 2**len(I) subsets for each restricted input.
        best = 0
        for mask in range(1,1 << len(I)):
            sel = [a for a in range(len(I)) if mask & (1 << a)]
            w = sum(weights[I[a]] for a in sel)
            if max(p[a] for a in sel) <= w:
                best = max(best,w)
        return best

    trials = nz = impossible = 0
    for p in product((0,3,6,8,9),repeat=m):
        vals = [int(success(coords[S],tuple(p[i] for i in coords[S])) > 0) for S in sets]
        for S in J:
            forced = tuple(0 if i in coords[S] else p[i] for i in range(m))
            D = success(coords[full],forced)
            diff = sum((-1)**B.bit_count()*vals[full ^ B] for B in sets if B & S == B)
            if any(all(p[i] > D for i in coords[bit]) for bit in (1,2,4) if S & bit):
                assert diff == 0
                impossible += 1
            trials += 1
            nz += int(diff != 0)
    print("Mixed differences, nonzero, ruled out by an absent block:",trials,nz,impossible)


def families():
    for k in range(1,6):
        n = 2**k
        H = [[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(n)]
        for i,j in product(range(n),repeat=2):
            assert sum(H[i][l]*H[l][j] for l in range(n)) == n*(i == j)
        assert sum(H[i][j]**2 for i,j in product(range(n),repeat=2) if i != j) == n*(n-1)
    assert F(11,23000)**50 > F(240)**9*F(1,2**13)**50
    assert 2*16*3*72 < 2**13
    assert F(15,8)-(2-F(9,50)) == F(11,200)
    assert 2*F(2**28)**2 == 2**57
    assert 2**70*F(1,2**36)**2/2 == F(1,8)
    print("Dense examples N=2,4,8,16,32 and margin constants passed.")


if __name__ == "__main__":
    families()
    hermite()
    events()
