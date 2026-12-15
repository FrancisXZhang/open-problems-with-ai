"""Finite checks for Notes 897-902, standard library, assertions enabled."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def check_shares():
    # Uniform discrete marginals, exchangeable under every permutation.
    # Probabilities and masses use units of 1/N, possible ties included.
    n = 12
    triples = [p for j in range(n)
               for p in permutations((j+1, (j+2) % n+1, (j*5+4) % n+1))]
    for i in range(3):
        assert all(sum(p[i] == k for p in triples) == 6 for k in range(1, n+1))
    counts = cases = 0
    for weights in [(1, 2, 3, 2, 3), (2, 2, 2, 1, 2), (3, 1, 1, 2, 1)]:
        assert sum(weights) < n
        # Directly list every nonempty successful subset for each sample.
        subsets = []
        for mask in range(1, 1 << 5):
            rows = [j for j in range(5) if mask & (1 << j)]
            subsets.append((sum(weights[j] for j in rows), rows))
        subsets.sort(reverse=True)
        for p4, p5 in product(range(n+1), repeat=2):
            def Q(h):
                return max(h+i*weights[3]+j*weights[4]
                           for i, j in product((0, 1), repeat=2)
                           if max(i*p4, j*p5) <= h+i*weights[3]+j*weights[4])
            direct = [F(0)]*3
            for p in triples:
                seq = p+(p4, p5)
                for mass, rows in subsets:
                    if all(seq[j] <= mass for j in rows):
                        for i in rows:
                            if i < 3:
                                direct[i] += F(n, mass)
                        break
                cases += 1
            d = Q(sum(weights[:3]))
            for i in range(3):
                w = weights[i]
                b = Q(w)
                other = [j for j in range(3) if j != i]
                j, k = other
                def mean(q, v=None):
                    num = sum(p[i] <= q and (max(p[j], p[k]) <= d or
                              (v is not None and min(p[j], p[k]) <= v))
                              for p in triples)
                    return F(num*n, q*len(triples))
                gap = F(0)
                for h in other:
                    v = Q(w+weights[h])
                    assert b < v < d
                    gap += (mean(v)-mean(d)+mean(b, v)-mean(v, v))/2
                assert gap == 1-direct[i]/len(triples)
                counts += 1
    print('Direct subset decisions:', cases, 'conditional share identities:', counts)


def check_derivatives():
    count = 0
    for i in range(101):
        r = F(1, 5)+i*F(2, 1500)
        a, c = 2*r/(1-r), (1-r)/(1+r)
        k2 = (1-r)/((1+r)*(1-2*r))
        l2, L2 = (1-a)**2*k2, (1+a)**2*k2
        assert k2 > 1 and 0 <= l2 < k2 < L2
        assert c*(1+a) == 1 and 1-c == a*c and 2*c*c <= F(8, 9)
        assert k2 == (2+a)/((2-a)*(1+a))
        delta, D = 2-c-k2, L2-l2
        assert delta == 1-a-l2 == 2*a*(1-a)/((2-a)*(1+a))
        assert D == 4*a*k2 and 0 <= delta <= D/10
        beta = D-delta
        assert beta == L2+a-1 > 0
        assert (delta == 0) == (r == F(1, 3)) == (l2 == 0)
        # For a single Laplace component 1-exp(-sx), the third-order
        # operation has two exponentials. Check both coefficients.
        for j in range(1, 41):
            s = D*F(j, 16)
            const = delta*(delta+beta)**2
            exp_coeff = -(delta-s)*(delta+beta-s)**2
            square = (s-D-delta/2)**2+delta*(D-delta/4)
            assert const == D**2*delta and square >= 0
            assert exp_coeff == -const+s*square
            assert -(-beta-s)*(-beta+beta-s)**2 == s*s*(s+beta)
            count += 1
    print('Derivative coefficients, including both endpoints:', count)


def check_counts():
    # Integer unit is alpha/m. Test the three forced thresholds in Note 901
    # by searching counts of the two usable batches at their interval midpoints.
    count = 0
    for d in range(6, 39):
        for v in range(3, d-1):
            for h in range(1, 4):
                q = max(i+j+h for i in range(v-1) for j in range(d-v)
                        if (not i or 2*(i+j+h) >= v-1) and
                           (not j or 2*(i+j+h) >= 2*d-1))
                assert q == (v-1, v, d)[h-1]
                count += 1
    print('Forcing thresholds in equal-mass configurations:', count)


def exp_bounds(x):
    n = 24
    partial = sum(x**j/factorial(j) for j in range(n+1))
    return partial, partial+x**(n+1)/factorial(n+1)/(1-x/(n+2))


def check_example():
    b = F(19, 10)
    assert F(79, 100)**2 < 2/F(22, 7)
    assert F(4, 5)**2 == 2/F(25, 8)
    assert exp_bounds(b*b/2)[1] < F(31, 5)
    assert exp_bounds(F(2))[0] > F(36, 5)
    assert exp_bounds(F(6))[1] < 410
    assert F(79, 100)*5/31*b/(1+b*b) > F(1, 20)
    assert F(4, 5)*5/36*3/7 < F(1, 20)
    assert (F(53, 200)*13)**2 < 12
    assert F(79, 100)/410*53/200 > F(1, 2000)
    assert 3*b*b/(1+b*b) > F(7, 3)
    assert 1+1/(3*b*b) < F(10, 9)
    for i in range(7):
        # Cleared numerators of R'-sR+1 for the two rational bounds.
        assert (1-i*i)-i*i*(1+i*i)+(1+i*i)**2 == 2
        u, w = i*i+2, i**3+3*i
        assert 2*i*w-u*(3*i*i+3)-i*u*w+w*w == -6
    assert 3/(1+F(7, 3)) == F(9, 10)
    assert 1-F(10, 9)/16 > F(93, 100)
    upper = -(F(93, 100)-F(9, 10))/7/2000+F(8, 7*10**6)
    assert upper == -F(1, 10**6)
    print('Five-percent example: conditional deficit / mass strictly below', upper)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check_shares()
    check_derivatives()
    check_counts()
    check_example()
