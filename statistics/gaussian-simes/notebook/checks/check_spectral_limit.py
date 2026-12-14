"""Finite checks for Notes 489-497. Gaussian probability proofs are not formalized."""
from itertools import product

from flint import arb, arb_mat, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 208


def tail(z):
    return (z/arb(2).sqrt()).erfc()


def risk(z):
    return (2/arb.pi()).sqrt()*(-z*z/2).exp()/tail(z)


def curves():
    # Note 493. Test two endpoints of the layer and its movement with the input.
    count = 0
    for i, j, k in product(range(1, 10), range(1, 11), range(1, 13)):
        b, v, z = arb(i)/10, arb(j)/3, arb(k)/3
        noise = (1-b*b).sqrt()

        def inside(x):
            return (tail((b*x-v)/noise)-tail((b*x+v)/noise))/2

        assert inside(-z).overlaps(inside(z))
        assert 1 > inside(z) > inside(z+arb(1)/10) > 0
        count += 1
    print("Two-line Gaussian section comparisons:", count)


def examples():
    # Build all vectors explicitly. The residual coordinates are shared.
    c = arb(3)/5
    vectors = [(1, 0), (-arb(1)/2, arb(3).sqrt()/2), (-arb(1)/2, -arb(3).sqrt()/2)]
    for n in range(1, 25):
        ident = [[int(i == j) for j in range(3*n)] for i in range(3*n)]
        rows = [[c.sqrt()*x, c.sqrt()*y]+[(1-c).sqrt()*t for t in ident[g*n+j]]
                for g, (x, y) in enumerate(vectors) for j in range(n)]
        matrix = arb_mat(rows+[[0, 0]+row for row in ident])
        gram = matrix*matrix.transpose()
        assert all(gram[i, i].contains(1) for i in range(6*n))
        second = sum(z*z for z in gram.entries())/(6*n)**2
        assert second.overlaps(arb(9)/200+arb(61)/(300*n))
        # Intervals straddling zero in the positive part require an enclosure.
        excess = 0
        for x in gram.entries():
            y = abs(x)-c
            if y > 0:
                excess += y
            elif not y < 0:
                excess += arb(0).union(y)
        excess /= (6*n)**2
        assert excess.overlaps((1-2*c+(1-c).sqrt())/(6*n))
        for i in range(3*n, 6*n):
            row = sum(gram[i, j]**2 for j in range(6*n))/(6*n)
            assert row.overlaps(arb(7)/(30*n))

        # Note 496, Section 2. Orthogonal basis for X,Y, then U and V.
        e = [[int(i == j) for j in range(n)] for i in range(n)]
        zero = [0]*n
        a = arb(9)/10
        p = [[1, 0]]*n+[[-2*a.sqrt()/3, (5*a).sqrt()/3]]*n+[[0, 0]]*n
        noises = [zero+zero]*n+[[(1-a).sqrt()*v for v in row]+zero for row in e]
        noises += [[v/arb(2).sqrt() for v in row+row] for row in e]
        load = arb_mat(p)
        full = arb_mat([line+noise for line, noise in zip(p, noises)])
        matrix = full*full.transpose()
        assert all(matrix[i, i].contains(1) for i in range(3*n))
        difference = matrix-load*load.transpose()
        assert (sum(z*z for z in difference.entries())/(3*n)**2).overlaps(arb(37)/(300*n))

        # Section 3. Squared residual Gram sum after the common plane.
        half = 1/arb(2).sqrt()
        rest = [[half*v for v in row]+[0]*(3*n) for row in ident]
        rest += [row+[0]*(3*n) for row in ident]+[[0]*(3*n)+row for row in ident]
        residual = arb_mat(rest)
        gram = residual*residual.transpose()
        assert (sum(x*x for x in gram.entries())/(9*n)**2).overlaps(arb(13)/(108*n))
    print("Three explicit Gram matrix families:", 3*24)


def fixed_noise():
    # Note 497. Use arbitrary absolute thresholds z <= z_* and move log-tail time by q.
    # Check that the proposed threshold q/R(z_*) below z is still at least z(t-q).
    trials = 0
    for upper, power in product((1, 2, 4, 8, 16, 32), (4, 5, 6, 8, 12, 20)):
        radius = risk(arb(upper))
        q = arb(1)/2**power
        sigma = q/(4*radius*(-q.log()).sqrt())
        b = (1-sigma*sigma).sqrt()
        for j in range(1, 13):
            z = arb(1)/2+(arb(upper)-arb(1)/2)*j/12
            assert -tail(z).log() > 3*q
            shifted = z-q/radius
            assert shifted > 0 and tail(shifted) < q.exp()*tail(z)
            margin = (b*z-shifted)/sigma
            assert margin > 2*(-q.log()).sqrt()
            assert tail(margin)/2 < q*q
            assert (-q).exp()*(1-q*q) > (1-q)**2
            trials += 1
    print("Log-tail shifts and fixed noise margins:", trials)


def budgets():
    from fractions import Fraction as F
    total = 0
    for ratio, dust in product(range(2, 201), range(100)):
        h = F(ratio, 1)
        beta = F(dust, 100)
        r = (h-beta)/(1-beta)
        assert beta/h+(1-beta/h)/r == 1/h
        assert (r >= 4) == (h >= 4-3*beta)
        assert (r >= 20) == (h >= 20-19*beta)
        total += 1
    print("Exact budget and level comparisons:", total)


def coupled_scores():
    # Note 497 (6). Scale by four to keep both scores and the distance integral.
    def score(row):
        return max(k*x for k, x in enumerate(sorted(row, reverse=True), 1))

    tables = {row: score(row) for row in product(range(4), repeat=4)}
    total = 0
    for x, a in tables.items():
        assert a == max(s*sum(v >= s for v in x) for s in range(4))
        for y, b in tables.items():
            cost = sum(abs(v-w) for v, w in zip(x, y))
            # (sqrt(a)-sqrt(b))^2 <= cost. Only square a positive left side.
            assert max(0, a+b-cost)**2 <= 4*a*b
            total += 1
    print("Exact paired score comparisons:", total)


def radial_shift():
    # Note 497 (8). At every tested radius x>=x0 a dilation boosts the tail ratio.
    total = 0
    for lower, step, multiple in product((1, 2, 4, 8), (4, 6, 10, 18), range(1, 13)):
        x0, u = arb(lower), arb(1)/2**step
        x = x0*(1+arb(multiple-1)/4)
        ratio = ((1+u)/(1-u))**2
        tau = ratio.log()/(x0*risk(x0))
        assert tail(x) > ratio*tail(x*tau.exp())
        total += 1
    print("Radial Gaussian tail comparisons:", total)


if __name__ == "__main__":
    curves()
    examples()
    fixed_noise()
    budgets()
    coupled_scores()
    radial_shift()
