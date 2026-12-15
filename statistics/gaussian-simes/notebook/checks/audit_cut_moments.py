"""Finite checks of the time inverses and kernel identities in Notes 681-687."""
from itertools import product
from math import cos, erfc, exp, fsum, pi, sin, sqrt


def discrete_inverses():
    n = 14
    locations = (2, 4, 7, 9, 12, 14)

    def margins(times):
        m = [0] * (n + 1)
        m[n] = n - times[n]
        for t in range(n-1, -1, -1):
            m[t] = min(t - times[t], m[t+1])
        return m

    def last(m, s):
        return max(t for t in range(n+1) if m[t] <= s)

    cuts = changes = pairs = flat = 0
    for v in product((0, 1, 2, 3), repeat=len(locations)):
        jumps = list(zip(locations, v))
        V = [sum(w for j, w in jumps if j <= i) for i in range(n+1)]
        m = margins(V)
        if m[1] <= 0:
            continue
        y = m[n]
        T = [last(m, s) for s in range(y)]
        for s, t in enumerate(T):
            assert m[t] == t-V[t] == s
            assert t == s + sum(w for p, w in jumps if m[p] <= s)
            assert n-t == y-s + sum(w for p, w in jumps if m[p] > s)
            for u in range(s+1, y):
                assert T[u]-t >= u-s
                pairs += 1
            cuts += 1
            flat += (t > 0 and m[t-1] == m[t])
        for p, w in product(locations, (1, 2, 3)):
            new = margins([v0 + w*(j >= p) for j, v0 in enumerate(V)])
            assert (new[1] > 0) == (w < m[p])
            if w < m[p]:
                assert all(new[q] == m[q]-w for q in range(p, n+1))
                for s in range(m[p]-w):
                    assert last(new, s) == T[s]
            changes += 1
    assert flat and pairs and changes
    print("Exact inverse cuts", cuts, "flat at the cut", flat)
    print("Exact expansion pairs", pairs, "jump comparisons", changes)


def energy_identity():
    count = 0
    for r in range(2, 36):
        for t, a, b in product(range(1, r), range(-6, 7), range(-6, 7)):
            left = -(r*a-t*b)**2 + (r-t)*r*a*a
            middle = -t*r*a*a+2*t*r*a*b-t*t*b*b
            right = -t*r*(a-b)**2+t*(r-t)*b*b
            assert left == middle == right
            count += 1
    print("Exact cancellation comparisons", count)


def atom_midpoint(h, mark, height, c, steps):
    """Integrate t_s directly for one jump and compare the derivative identity."""
    p = mark*h
    A = height*sqrt(h)
    c *= sqrt(h)
    lhs, rhs = [], []
    for i in range(steps):
        theta = pi*(i+0.5)/(2*steps)
        v = p*sin(theta)**2
        a = p*cos(theta)**2
        y = h-v
        dv = pi*p*sin(theta)*cos(theta)/steps
        mass = A*exp(-A*A/(2*v))*dv/(sqrt(2*pi)*v**1.5)
        k = c*c/(2*y)
        j = y**(-1.5)*exp(-k)
        w = sqrt(a/(h-p))
        tail = ((1-2*k)*sqrt(pi)*erfc(sqrt(k)*w)/(2*sqrt(k))
                + exp(-k*w*w)/w)
        cut = y*j/c + v*sqrt(2/pi)*exp(-k)*tail/(y*y)
        lhs.append(mass*cut)
        rhs.append(mass*j*(A+c+h/c-h*c/y))
    return fsum(lhs), fsum(rhs)


def one_atom(h, mark, height, c):
    """Cancel the leading midpoint error separately on the two sides."""
    lo = atom_midpoint(h, mark, height, c, 2048)
    hi = atom_midpoint(h, mark, height, c, 4096)
    x, y = [(4*fine-coarse)/3 for fine, coarse in zip(hi, lo)]
    assert x > 0 and abs(x-y) < 1e-9*abs(x), (h, mark, height, c, x, y)


def two_jumps(a, b, y, steps=2048):
    """Check the rational comparison in Note 683 and integrate its majorant."""
    raw, upper = [], []
    for i in range(steps):
        theta = pi*(i+0.5)/(2*steps)
        u = a+(b-a)*sin(theta)**2
        factor = 2*pi*sqrt(a)/(u*steps)
        raw.append(factor*(b-u)/(y-u))
        upper.append(factor*b/y)
    bound = 2*pi*sqrt(b)/y
    assert fsum(raw) <= fsum(upper)
    assert abs(fsum(upper)-bound) < 1e-11*bound


def numerical():
    n = m = 0
    for args in product((0.1, 0.5, 1), (0.15, 0.5, 0.92),
                        (0.2, 0.8, 1.2), (0.25, 0.9, 1.6)):
        one_atom(*args)
        n += 1
    for y, relb, rela in product((0.1, 0.5, 1), (0.1, 0.6, 0.9999),
                                 (0.005, 0.1, 0.5, 0.99)):
        b = relb*y
        two_jumps(rela*b, b, y)
        m += 1
    print("Floating one-atom moment comparisons", n, "relative tolerance 1e-9")
    print("Floating two-jump integral comparisons", m, "relative tolerance 1e-11")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    discrete_inverses()
    energy_identity()
    numerical()
