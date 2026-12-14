"""Trivariate Simes at low levels. Outer region, outward-rounded Arb."""

from flint import arb, ctx
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 100
Z, O = arb(0), arb(1)
pi = arb.pi()
rt = arb(2).sqrt()


def amin(*args):
    v = arb(args[0])
    for w in args[1:]:
        v = v.min(w)
    return v


def amax(*args):
    v = arb(args[0])
    for w in args[1:]:
        v = v.max(w)
    return v


@lru_cache(None)
def quant(hkey):
    h = arb(hkey) / 100000
    if not hkey:
        return tuple((arb(i) / 4).log() for i in (2, 3, 5, 6)) + (O,)
    b = O / h.sqrt()
    # t is half of the absolute tail at b.
    t = (b / rt).erfc() / 2
    c = rt * t.erfcinv()
    m = c * t * (pi / 2).sqrt() * (c * c / 2).exp()
    return tuple((b * b - 2 * (t * i / 2).erfcinv() ** 2) / 2 for i in (2, 3, 5, 6)) + (
        m,
    )


def mpowneg(r, z):
    assert z > 0 and r >= 0
    return (-2 * r / z).exp()


def makegrid(n):
    # Jensen lower estimates for the normalized diagonal tail integral.
    pts = []
    for j in range(10 * n):
        a = arb(j) / n
        b = a + O / n
        w = (-a).exp() - (-b).exp()
        center = 1 + ((-a).exp() * a - (-b).exp() * b) / w
        pts.append((center, w))
    return pts


pts = makegrid(5)


def diag(l, g, lam, H, B, m):
    # r>=l, g>=h_k*(1+r)/(1-r); H>=h_k*(1+r).
    I = sum(w / ((1 + 2 * g * s).sqrt() * (1 + H * s)) for s, w in pts)
    return ((1 + l) / m) ** 2 * (-2 * lam * B).exp() * I


def values(l, r, low, high, G):
    # h in [low,high]/100000 and h*(1+rho)/(1-rho) <= G
    hi = arb(high) / 100000
    lo = arb(low) / 100000
    c0, b0, _, _, m = quant(low)
    c1, _, d1, a1, _ = quant(high)
    _, _, _, a0, _ = quant(low)
    kl = l / (1 + l)
    kr = r / (1 + r)
    H = 1 - 2 * lo * c1
    aa = diag(l, G / H, kl, hi * (1 + r) / H, c1, m)
    p = ((-kr * c0).exp() + 2 * (-kr * b0).exp() + 1) / 4
    q = (1 + 2 * (-kl * d1).exp() + (-kl * a1).exp()) / 4
    na = mpowneg(l, hi * (1 - l * l) * (1 / (1 - 2 * hi * a0)))
    nb = mpowneg(l, hi * (1 - l * l))
    D = amax(Z, aa - (1 + nb) * p * p)
    W = (1 + na) * (p + q) ** 2
    return D, W, p, q, na


def ratio(l, r, h):
    assert l < 1 and r < 1 and h > 0
    return (
        ((1 - r * r) / (1 - l * l)).sqrt() * ((l / (1 + l) - r / (1 + r)) / h).exp()
    ).min(O)


def high():
    # compact region rho>=.75, h*(1+rho)/(1-rho)<=25/16.
    count = 0
    for i in range(150, 200):
        l = arb(i) / 200
        r = arb(i + 1) / 200
        for j in range(100):
            g = arb(j + 1) / 64
            low = max(0, int(100000 * j * (199 - i) // (64 * (201 + i))))
            high = min(
                22200,
                (100000 * (j + 1) * (200 - i) + 64 * (200 + i) - 1) // (64 * (200 + i)),
            )
            assert low <= high
            D, W, *_ = values(l, r, low, high, g)
            assert D > arb("2.15") and W - D < arb("2.10")
            count += 1
    print(
        "Strong correlations in the outer region:",
        count,
        "boxes, D>2.15 and W-D<2.10 in normalized units.",
    )


def lowY():
    count = 0
    for i in range(150):
        l = arb(i) / 200
        r = arb(i + 1) / 200
        for j in range(37):
            h = arb(j + 1) * 6 / 1000
            D, W, *_ = values(l, r, j * 600, (j + 1) * 600, h * (1 + r) / (1 - r))
            v = ratio(r, arb(3) / 4, h) * (W - D)
            assert v < arb("2.10")
            count += 1
    print(
        "Smaller correlations:", count, "boxes, W-D<2.10 after comparison to rho=3/4."
    )


def cap(mu, frac, ct):
    if not mu < 1:
        return O
    arg = (1 - mu) * frac
    return amin(O, (arg / rt).erfc() / 2 + ct)


def cert_mid(h0, h1, X, Y, Zi, sign):
    # X,Y,Zi are ordered intervals for the absolute correlations.
    l, x, dx, _, _, _, _ = X
    m, y, dy, _, _, _, _ = Y
    n, z, dz, W, p, q, na = Zi
    h = arb(h1) / 100000
    B = dx / ratio(z, l, h) + dy / ratio(z, m, h)
    # Negative product with a negative determinant throughout the box.
    if sign < 0 and l * l + m * m + n * n + 2 * l * m * n > 1:
        return 3
    if B > W:
        return 1
    zn, zz = (n, z) if sign == 1 else (-z, -n)
    P = (x + y) / (1 + zn)
    D = (x - m) / (1 - zz)
    sm = 1 - (x + y) ** 2 / (2 * (1 + zn)) - (x - m) ** 2 / (2 * (1 - zz))
    s = sm.sqrt() if sm > 0 else Z
    # x,y point to the central test. The remaining edge is signed.
    aa = (1 + z) ** 2 * 2 ** (2 * z / (1 + z))
    eta = 2 * (O / 25) ** (1 / (1 + z))
    total = Z
    for u, v, rel in (
        (P * arb("1.47"), P * arb("1.23"), O if sign == 1 else na),
        (
            P * arb(".235") + D * arb("1.235"),
            P * arb(".115") + D * arb("1.115"),
            na if sign == 1 else O,
        ),
    ):
        tail = cap(u, arb("2.39"), arb("0.009"))
        val = aa * amin(O, tail + eta)
        band = cap(v, arb("1.95"), arb(".026"))
        c1 = amin(band, arb(".204") / s) if s > 0 else band
        c2 = amin(band, arb(".079") / s) if s > 0 else band
        total += rel * (val + c1 * q * q + 2 * c2 * p * q)
    if B + dz > total:
        return 2
    return 0


def middle():
    # Grid in h and ordered absolute correlations, both choices of sign.
    count = [0] * 4
    step = 15
    for h0 in range(0, 22200, 1200):
        h1 = min(h0 + 1200, 22200)
        h = arb(h1) / 100000
        bins = []
        for i in range(0, 750, step):
            l, r = arb(i) / 1000, arb(i + step) / 1000
            bins.append((l, r, *values(l, r, h0, h1, h * (1 + r) / (1 - r))))
        for a in range(300 // step, len(bins)):
            for b in range(a + 1):
                for c in range(b + 1):
                    for sign in (1, -1):
                        flag = cert_mid(h0, h1, bins[a], bins[b], bins[c], sign)
                        count[flag] += 1
                        if flag == 1:
                            count[flag] += 1
                            break
                        assert flag > 0
    assert sum(count) == 19 * 2 * sum((a + 1) * (a + 2) // 2 for a in range(20, 50))
    print(
        "Middle region. Unresolved, projection, conditional bound, excluded by determinant:",
        *count,
    )


if __name__ == "__main__":
    high()
    lowY()
    middle()
