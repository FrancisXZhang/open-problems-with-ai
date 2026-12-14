"""Integer checks for the power approximation and mixed partials in Note 397."""
from itertools import product
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Use Python without -O")

# Grid v=j log(x), d=1/p. The choice p=8 is a finite check only.
x, p, m, n, q = F(9, 8), 8, 3, 8, 18
assert x**q >= n and x-1 == F(1, p)
# Scale each summand by an integer absorbing all powers of x, including below W.
scale = 8**(n-1)*9**((p-1)*(n-1))
soft = [[scale*x**(j-p*max(j-i, 0)) for j in range(n)] for i in range(n)]
assert all(z.denominator == 1 for row in soft for z in row)
soft = [[int(z) for z in row] for row in soft]

count = diff = 0
for obs in product(range(n), repeat=m):
    # SUP over all real times, using that maxima occur at observations.
    sharp = max(x**i*sum(t >= i for t in obs)/m for i in obs)
    rows = [[soft[i][j] for i in obs] for j in range(n)]
    sums = [sum(row) for row in rows]
    Z = sum(s**q for s in sums)
    assert (sharp*m*scale)**q <= Z <= (x*sharp*m*scale*p/(p-1))**q
    count += 1
    # At a kink take either side for each coordinate separately. The derivative
    # of each summand in its own W-coordinate has magnitude 0 or p times itself.
    for signs in product((False, True), repeat=m):
        grad = [[p*v if (i<j or (i==j and sign)) else 0
                 for v, i, sign in zip(row, obs, signs)] for j, row in enumerate(rows)]
        first = [sum(s**(q-1)*g[i] for s,g in zip(sums,grad)) for i in range(m)]
        # First derivatives of log(Z)/q have common denominator Z.
        assert sum(first) <= p*Z
        total = 0
        for i,j in ((0,1), (0,2), (1,2)):
            joint = sum(s**(q-2)*g[i]*g[j] for s,g in zip(sums,grad))
            # Direct mixed derivative of log(Z)/q, times Z squared.
            direct = (q-1)*joint*Z-q*first[i]*first[j]
            # Mean mixed partial of the log counts plus q times covariance.
            by_covariance = -joint*Z+q*(joint*Z-first[i]*first[j])
            assert direct == by_covariance
            total += 2*abs(direct)
        assert total <= p*p*(1+2*q)*Z**2
        diff += 1
print(count, "integer maximum comparisons,", diff, "sided gradient and Hessian checks")
print("The interpolation of the continuous Gaussian density is not tested here.")
