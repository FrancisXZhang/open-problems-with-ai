"""Integer certificate for the shifted normal interval in Note 1172.

Standard Python only.  A tile contains all real x=a-m and m between its
endpoints.  The computation uses no floating point operations.
"""
from collections import Counter

N = 512
S = 1 << 60
P = 22


def ceil_div(a, b):
    return -((-a) // b)


def need(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def exp_bounds(i):
    # x=i/N.  Bound exp(-x^2/2) using 2^P copies of exp(-x^2/2^(P+1)).
    w = i*i
    den = 2*N*N*(1 << P)
    need(w < den)
    lo = S*(den-w)//den
    hi = ceil_div(S*den, den+w)
    for _ in range(P):
        lo = (lo*lo)//S
        hi = ceil_div(hi*hi, S)
    need(0 <= lo <= hi <= S, i, lo, hi)
    return lo, hi


def tables():
    lower, upper, area = [], [], [0]
    for i in range(28*N+1):
        lo, hi = exp_bounds(i)
        lower.append(lo)
        upper.append(hi)
        if i:
            # Right endpoint sum.  Units are 1/(N*S).
            area.append(area[-1]+lo)
    return lower, upper, area


def verify(lower, upper, area, constant=9):
    # All expressions multiplied by 10*N^3*S.
    # A decreasing exponential and an increasing integral are used on
    # each of the two endpoints x and u=x+2m.
    counts = Counter()
    pending = [(x*N, m*N, N) for x in range(4) for m in range(12)]
    smallest = None
    while pending:
        x, m, step = pending.pop()
        a = x+m
        b = a+2*step
        u = x+2*m
        v = u+3*step
        if b <= N:  # a_real<=1
            counts['small'] += 1
            continue
        lhs = ((constant*N*N+4*m*m)*(area[x]+area[u])
               + 2*a*N*N*(lower[x+step]+lower[v]))
        rhs = (10*b*b-4*N*N)*((x+step)*upper[x]+v*upper[u])
        if lhs > rhs:
            counts[step] += 1
            if smallest is None or lhs-rhs < smallest:
                smallest = lhs-rhs
            continue
        if step == 1:
            return False, (x, m, step, lhs-rhs)
        h = step//2
        need(2*h == step)
        for dx in (0, h):
            for dm in (0, h):
                pending.append((x+dx, m+dm, h))
    return True, (counts, smallest)


def main():
    need(N > 0 and not (N & (N-1)))
    lower, upper, area = tables()
    need(25*area[4*N] > 31*N*S)  # integral at 4 is greater than 1.24
    need(2000*upper[4*N] < S)
    print("mesh denominator", N, "exp scale", S, "squarings", P)
    ok, result = verify(lower, upper, area)
    need(ok, result)
    counts, smallest = result
    print("tiles entirely at a<=1", counts['small'])
    print("certified tiles by side length in mesh units",
          sorted((k, v) for k, v in counts.items() if k != 'small'))
    print("total terminal tiles", sum(counts.values()))
    print("minimum scaled lower bound on tested tiles", smallest)
    need(smallest and smallest > 0)
    print("OK")


if __name__ == "__main__":
    main()
