"""Finite identities used in Notes 825-831. Standard library only.

These checks do not prove the uniform small-correlation estimates.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial


def crossings():
    # A rank b in 1..d+1 contributes to counts r>=b. The last rank hits none.
    cells = jumps = labeled = 0
    for d in range(1, 10):
        for row in combinations_with_replacement(range(1, d+2), d-1):
            mult = factorial(d-1)
            for a in set(row):
                mult //= factorial(row.count(a))
            hits = [0]+[sum(b <= r for b in row) for r in range(1, d+1)]
            # With the moving item in bin l and l+1, respectively.
            last = [max([0]+[r for r in range(1, d+1)
                               if hits[r]+int(r >= a) >= r])
                    for a in range(d+2)]
            for l in range(1, d+1):
                for k in range(1, l+1):
                    jump = last[l] >= k > last[l+1]
                    inside = hits[l] == l-1 and all(
                        hits[r] < r for r in range(k, l))
                    outside = all(hits[r]-hits[l] < r-l
                                  for r in range(l+1, d+1))
                    assert jump == (inside and outside)
                    cells += 1
                    labeled += mult
                    jumps += jump
    assert labeled == sum((d+1)**(d-1)*d*(d+1)//2 for d in range(1, 10))
    return cells, jumps, labeled


def shares():
    # Equal masses of one grid unit in the group. Fixed external p-values
    # produce equally spaced or irregular thresholds. All columns uniform.
    grid = 17
    cases = rows = 0
    for n in range(2, 9):
        d = n-1
        for base in range(1, 5):
            sample = [tuple(1+((i+1)*t+base*i*i) % grid for i in range(n))
                      for t in range(grid)]
            assert all(sorted(col) == list(range(1, grid+1))
                       for col in zip(*sample))
            for marks in ((0,), (1,), (3,), (6,), (1, 2), (1, 4), (2, 3)):
                # At threshold j+1, restore the masses with marks <=j.
                levels = [j+1+sum(1 for a in marks if a <= j)
                          for j in range(n)]
                assert levels[-1] < grid
                # p-values on an integer grid. The same calculation works
                # for any strictly increasing levels, even with no outside law.
                exact = [0]*n
                tails = [[0]*n for k in range(n)]
                mass = F(0)
                for row in sample:
                    rows += 1
                    best = max([0]+[l for l in range(1, n+1)
                                    if sum(x <= levels[l-1] for x in row) >= l])
                    if best:
                        mass += F(best, levels[best-1])
                    for i in range(n):
                        other = row[:i]+row[i+1:]
                        j = max([0]+[l for l in range(1, n)
                                      if sum(x <= levels[l] for x in other) >= l])
                        assert (row[i] <= levels[j]) == (
                            best > 0 and row[i] <= levels[best-1])
                        if row[i] <= levels[j]:
                            exact[j] += 1
                        for k in range(1, j+1):
                            for l, level in enumerate(levels):
                                tails[k][l] += row[i] <= level
                P = [F(x, level) for x, level in zip(exact, levels)]
                T = [[F(x, level) for x, level in zip(r, levels)] for r in tails]
                assert mass == sum(P)
                for k in range(1, n):
                    rest = sum(T[r][r-1]-T[r][r] for r in range(k+1, n))
                    assert n-mass == T[1][0]-T[k][k]-sum(P[1:k])+rest
                cases += 1
    return cases, rows


def swap():
    # The quadratic form is linear in P. Test a basis of symmetric matrices.
    tests = 0
    for n in range(2, 9):
        for a in range(n):
            for b in range(a, n):
                P = [[0]*n for _ in range(n)]
                P[a][b] = P[b][a] = 1
                for j in range(1, n):
                    for x, q in product((-1, 0, 1), repeat=2):
                        u = [x]+[k+2 for k in range(1, n)]
                        u[j] = q
                        v = u[:]
                        v[0], v[j] = v[j], v[0]
                        diff = (v[a]*v[b]-u[a]*u[b])*(1+(a != b))
                        rhs = 2*sum((P[j][r]-P[0][r])*u[r]
                                    for r in range(n) if r not in (0, j))
                        rhs += (P[j][j]-P[0][0])*(x+q)
                        assert diff == (x-q)*rhs
                        tests += 1
    return tests


def energy():
    count = cases = 0
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        A = [[0]*n for _ in range(n)]
        for i, j in pairs:
            A[i][j] = A[j][i] = (5*i+3*j+2*i*j) % 9-4
        A[0][1] = A[1][0] = -4
        avg = F(sum(A[i][j]**2 for i, j in pairs), len(pairs))
        m = factorial(n)*2**n
        sums = [[0, 0] for _ in range(n)]
        for p in permutations(range(n)):
            for s in product((-1, 1), repeat=n):
                count += 1
                B = [0]*n
                C = 0
                for l in range(1, n):
                    for j in range(l):
                        w = s[l]*s[j]*A[p[l]][p[j]]
                        B[l] += w
                        B[j] += w
                        C += w
                    assert sum(B) == 2*C
                    # 5*S at theta=2/5.
                    score = 3*B[0]+2*C
                    sums[l][0] += score
                    sums[l][1] += score**2
        for l in range(1, n):
            assert sums[l][0] == 0
            assert F(sums[l][1], m) == avg*(25*l+4*comb(l, 2))
            cases += 1
    return count, cases


def binomial():
    tests = 0
    for d in range(1, 21):
        for b in (1, 2, 4, 6, 8, 10):
            p = F(b, 11)
            top = p-p**d*(1-p)/(1-p**d)
            total = first = 0
            for k in range(d):
                w = comb(d, k)*b**k*(11-b)**(d-k)
                first += w*k
                total += w
                # Initial segments generate decreasing nonnegative weights.
                assert F(first, d*total) <= top < p
                tests += 1
            assert F(first, d*total) == top
    return tests


if __name__ == '__main__':
    print("Boundary cells, jumps, labeled cases:", *crossings())
    print("Discrete share examples, sample rows:", *shares())
    print("Quadratic swap evaluations:", swap())
    print("Signed permutations, second moments:", *energy())
    print("Binomial initial segments:", binomial())
    print("The continuous estimates and the uniform existence proof need review.")
