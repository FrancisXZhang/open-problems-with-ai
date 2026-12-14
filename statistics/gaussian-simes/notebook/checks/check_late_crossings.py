"""Small reproducible checks for Notes 478-488. No probability theorem is automated."""
from fractions import Fraction
from itertools import product

from flint import arb, arb_mat, ctx, fmpq, fmpq_mat

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 224


def frobenius2(m):
    return sum(x*x for x in m.entries())


def vector_checks():
    # Rank-one updates with exact, signed, rational unit vectors.
    tested = 0
    for d in (2, 3, 5, 8):
        eye = fmpq_mat([[int(i == j) for i in range(d)] for j in range(d)])
        for seed in range(1, 17):
            q, vectors = [], []
            n = 3*d+2
            h = fmpq_mat(d, d)
            g = fmpq_mat(d, 1)
            for j in range(n):
                u = fmpq_mat([[((k+1)*(seed+3*j)+j*j+7) % 29-14] for k in range(d)])
                if not frobenius2(u):
                    u[0, 0] = 1
                # Reflect a coordinate direction.
                v = eye-2*u*u.transpose()/frobenius2(u)
                a = fmpq_mat([[v[k, j % d]] for k in range(d)])
                assert frobenius2(a) == 1
                weight = fmpq(1+(seed+11*j) % 13, 32*n)
                h += weight*a*a.transpose()
                g += (-1)**j*weight*a
                q.append(weight)
                vectors.append(a)
            f2 = frobenius2(h)
            assert sum(q[i]*q[j]*(vectors[i].transpose()*vectors[j])[0, 0]**2
                       for i, j in product(range(n), repeat=2)) == f2
            assert frobenius2(g)**2 <= sum(q)**2*f2
            assert f2 <= fmpq(1, 4)
            plus, minus = (eye+h).det(), (eye-h).det()
            assert plus > 0 and minus > 0
            assert plus*minus == (eye-h*h).det() >= 1-f2
            y = fmpq_mat([[seed*(k+1)-10] for k in range(d)])
            tilt = [(frobenius2(y)-frobenius2(y+s*g))/2 for s in (1, -1)]
            assert sum(tilt) == -frobenius2(g)
            jac = (arb(tilt[0]).exp()*arb_mat(eye+h).det()
                   *arb(tilt[1]).exp()*arb_mat(eye-h).det())
            assert jac > arb(-2).exp()
            assert jac.overlaps(arb(-frobenius2(g)).exp()*arb(plus*minus))
            tested += 1
    print("Rational Gram matrices and paired Gaussian Jacobians:", tested)


def record_checks():
    # Arbitrary clipped values for the old score and three new times.
    # At time j the previous winner is evaluated at its shifted position.
    count = skipped = repeated = 0
    for old, old1, x, shifted_x, y, shifted_y, z in product(range(5), repeat=7):
        # Upper bound the record lengths even if some earlier tests are ignored.
        pieces = [max(0, x-old1), max(0, y-shifted_x), max(0, z-shifted_y)]
        drops = max(0, old-old1)+max(0, x-shifted_x)+max(0, y-shifted_y)
        # Note 485 lists positive lengths. A retained predecessor must be below
        # its successor at the new position. A missing time cannot be inserted
        # at a different position as if it were a record.
        if not all(pieces):
            skipped += 1
            continue
        assert sum(pieces) <= 4-old+drops
        repeated += int(sum(pieces) > 4-old)
        count += 1
    assert repeated > 0 and count+skipped == 5**7
    print("Three positive records / cases requiring a decline allowance:", count, repeated)

    # Exhaustive comparison including omissions. Every predecessor is checked
    # at each position. Charge only the drop of the last retained predecessor.
    count = 0
    for a, b, c, d, e, f, g, h, i, j in product(range(3), repeat=10):
        # Rows are [old, first, second, third] at successive positions.
        rows = [[a], [b, c], [d, e, f], [g, h, i, j]]
        cost = 0
        latest = 0
        used = 0
        for pos in range(1, 4):
            length = max(0, rows[pos][-1]-max(rows[pos][:-1]))
            if length:
                cost += max(0, rows[latest][latest]-rows[pos][latest])
                latest = pos
                used += length
        assert used <= 2-a+cost
        count += 1
    print("Height tables including skipped records:", count)


def exponent_checks():
    count = 0
    for j in range(128):
        d = Fraction(1, 8*32**j)
        assert 0 < d/8 < 3*d/16 < d/4
        assert 1-d < 1-3*d/4 < 1-d/2 < 1-d/16 < 1-d/32
        assert d/2-d/16-d/4 == 3*d/16
        assert (32/d)*(d/8-3*d/4) == -20
        count += 1
    print("Exact exponent comparisons along the ladder:", count)


def half_system():
    # Direct signed Gram matrices vs. the closed form. The second half can
    # duplicate the first, so all blocks are singular as a full matrix.
    count = 0
    for n in range(3, 41):
        t = arb(n).log()
        r = 1/t
        assert 0 < r < 1
        a = arb_mat([[arb(1) if i == j else (-1)**(i+j)*r
                      for j in range(n)] for i in range(n)])
        v = frobenius2(a)/(n*n)
        first = sum((t*abs(x)).exp() for x in a.entries())/(4*n*n)
        second = t*t*v/4
        assert first.overlaps((1+arb(1).exp()*(n-1)/n)/4)
        assert second.overlaps((1+(t*t-1)/n)/4)
        assert v.overlaps((1+(n-1)*r*r)/n)
        assert first < 1 and second > arb(1)/4
        count += 1
    print("Half-system overlap and second-moment formulas:", count)


if __name__ == "__main__":
    vector_checks()
    record_checks()
    exponent_checks()
    half_system()
