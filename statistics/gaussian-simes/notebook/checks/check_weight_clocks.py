"""Exact finite tests for Notes 428–436. Run with standard Python 3.10+."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def schedules():
    # Integer logs with base 2 and integer offsets. Track every ordered
    # pair, including non-neighbours, to test the coefficient separately.
    total = pairs = 0
    for w in (5, 6, 9, 12):
        gap = w//4
        for times in combinations_with_replacement(range(2*w, 4*w+1), 3):
            scale = 2**max(times)
            weights = [scale >> t for t in times]
            bad_sum = 0
            for shift in range(w):
                active = {}
                for i, t in enumerate(times):
                    a = ((t-shift)//w)*w+shift
                    if min(t-a, w+a-t) < gap:
                        bad_sum += weights[i]
                    else:
                        active[i] = a
                        assert (scale >> (a+w)) * (2**gap) <= weights[i]
                for i, a in active.items():
                    for j, b in active.items():
                        start = min(a,b)
                        common = sum((1 << s) for s in range(start))
                        budget = scale * min(weights[i], weights[j])
                        assert common*weights[i]*weights[j]*2**gap <= budget
                        if a < b:
                            assert 2**(a+gap)*weights[i]*weights[j] <= budget
                        pairs += 1
                total += 1
            assert bad_sum <= 2*gap*sum(weights)
    print(total, "offset schedules,", pairs, "ordered pair budget checks")


def record_bounds():
    # New records on different vertical lines are connected only at
    # indices with a positive increment. Heights range from 0 to 2.
    tested = 0
    for vals in product(range(3), repeat=10):
        rows = [vals[:1], vals[1:3], vals[3:6], vals[6:]]
        lengths = [max(0, row[-1]-max(row[:-1], default=0)) for row in rows]
        for i, row in enumerate(rows):
            assert lengths[i] == sum(all(x < level for x in row[:-1])
                                     and row[-1] >= level for level in (1,2))
        pos = [i for i, a in enumerate(lengths) if a]
        loss = sum(max(0,rows[i][i]-rows[j][i]) for i,j in zip(pos,pos[1:]))
        assert sum(lengths) <= 2 + loss
        tested += 1
    print(tested, "record arrays with direct height counts")


def replacement():
    # Auxiliary tests for a single transition (Note 433). Enumerate
    # continuation by the uniform integer numerator with strict inequality.
    cases = 0
    for ell in range(2,20):
        k = ell-1
        for a in range(k):
            for c in range(k-a):
                p = Q(a,ell-c)
                assert p == Q(sum(a*(ell-c)+v*c >= v*ell
                                  for v in range(1,ell-c+1)), ell-c)
                for b in range(a+1):
                    for f in range(c+1):
                        assert k*p+(1-p)*f <= b+f+(a-b)+p*(c-f)
                        cases += 1
    # Swap genuine tests for fractional tests in reverse order;
    # the off-event errors must have disjoint first occurrences.
    products = 0
    for n in range(1,6):
        for raw in product((0,1),repeat=n):
            for p in product((Q(0),Q(1,2),Q(1)),repeat=n):
                surv = [Q(1)]
                for v in p[::-1]:
                    surv.append(surv[-1]*(1-v))
                past = Q(1)
                diff = rare = Q(0)
                for j in range(n):
                    diff += past*(raw[j]-p[j])*surv[n-j-1]
                    rare += past*raw[j]*surv[n-j-1]
                    past *= 1-raw[j]
                assert diff == surv[-1]-past and 0 <= rare <= 1
                products += 1
    print(cases, "fractional stops,", products, "backward replacements")


def repetitions():
    # Note 436. Count collisions both by ordered copies and by layer.
    for n in range(4,260):
        m = n*n*2**n
        assert sum(n*2**j*2**(n-j) for j in range(1,n+1)) == m
        copies = sum(n*2**j*2**(2*(n-j)) for j in range(1,n+1))
        assert Q(copies,m*m) == Q(2**n-1,2**n*n**3)
        assert Q(copies,m) == Q(2**n-1,n)
    print("256 repeated-test counts (integer arithmetic)")


if __name__ == '__main__':
    schedules()
    record_bounds()
    replacement()
    repetitions()
    print("Finite identities only. No Gaussian integral or limit is certified here.")
