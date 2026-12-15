"""Direct radial integration at the endpoints in Note 1076.

Run with python-flint 0.9.0. Only the input table is shared with the
integer check. No log-concavity or exponential majorant on the right.
"""
from flint import arb as A, ctx
from check_ray_ranks import levels, starts, rows

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 128


def tail(k, x):
    # Integral from x to infinity of r^k exp(-r^2/2).
    e = (-x*x/2).exp()
    if k % 2 == 0:
        t = (A.pi()/2).sqrt()*(x/A(2).sqrt()).erfc()
    else:
        t = e
    for j in range(k % 2 + 2, k+1, 2):
        t = x**(j-1)*e+(j-1)*t
    return t


def radial(c, n, a):
    sigma = (1-c*c).sqrt()
    A0 = a*(1+c)/sigma
    negative = (sigma*tail(n, A0)/a-(1-c)*tail(n-1, A0))/(2*c)
    assert negative > 0
    Rmax = A0*(2*c-1)
    parts = 128
    while True:
        step = Rmax/parts
        # Use disjoint intervals counting back from the cutoff.
        lb = A(0)
        right, power = Rmax, Rmax**n
        for k in range(parts-1, -1, -1):
            left = k*step
            lp = left**n
            y = (a+sigma*right)/c
            lb += (power-lp)/n*(a/y)*((a*a-y*y-right*right)/2).exp()
            if lb > negative:
                return parts, parts-k
            right, power = left, lp
        assert parts < 65536
        parts *= 2


def main():
    print("c/0.001  level(%)  rank  subdivisions  intervals used")
    count = 0
    for key, *ranks in rows:
        c = A(key)/1000
        for pct, z, n in zip(levels, starts, ranks, strict=True):
            a = A(z)/10000
            assert (a/A(2).sqrt()).erfc() > A(pct)/100
            if n:
                parts, used = radial(c, n, a)
                print(f"{key:4d} {pct:8d} {n:8d} {parts:10d} {used:12d}")
                count += 1
    print(f"Direct radial comparisons passed: {count}.")


if __name__ == "__main__":
    main()
