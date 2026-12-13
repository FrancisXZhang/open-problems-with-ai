"""Small exact checks for notes 39 and 40. No LP, floating point or external dependencies."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

M = ((5, 5, 0, 2, 3),
     (5, 5, 5, 0, 0),
     (0, 5, 5, 0, 5),
     (2, 0, 0, 10, 3),
     (3, 0, 5, 3, 4))
N = len(M)
def prefix(x, y):
    # x,y in grid units. Return 75 C(x/5,y/5).
    def frac(x, i):
        return min(1, max(0, x - i))
    return sum(M[i][j] * frac(x, i) * frac(y, j)
               for i in range(N) for j in range(N))

def maximal(p, t, offset=0):
    q = sum(t)
    while True:
        r = sum(w for x,w in zip(p,t) if x <= q+offset)
        if r == q:
            return r
        q = r

def reject(p, t):
    return any(x <= sum(w for y,w in zip(p,t) if y <= x) for x in p)

def single():
    n = 7
    checked = 0
    for t in product(range(1,n),repeat=3):
        for s in range(1,n-sum(t)+1):
            for p in product(range(1,n+1),repeat=len(t)):
                lhs = sum(reject(p+(x,), t+(s,)) for x in range(1,n+1))
                rhs = s+(n-sum(t)-s)*reject(p,t)
                rhs += sum(w*reject(p,t[:i]+(w+s,)+t[i+1:]) for i,w in enumerate(t))
                assert lhs == rhs
                checked += 1
    print('Single identity, grid 7:',checked,'cases')

def pair():
    assert all(sum(r)==15 for r in M) and tuple(zip(*M))==M
    pqd = [prefix(i,j)-3*i*j for i,j in product(range(N+1),repeat=2)]
    print('75 x PQD on corners:', min(pqd),max(pqd))
    assert min(pqd) >= 0
    coefs = []
    for l in range(N):
        for k in range(l+1):
            def gap(t):
                w = l+t
                return prefix(k,w)+prefix(w,w-k)-prefix(w,w)
            a,b,c = map(gap, (Q(0),Q(1,2),Q(1)))
            coefs.extend([a,2*b-Q(a+c,2),c])
    assert min(coefs)>=0
    print('75 x Simes gap, Bernstein coefficient counts:', sorted((str(x),n) for x,n in Counter(coefs).items()))
    tally=check=0
    for p in product(range(1,N+1),repeat=4):
        i,j,k,l=p
        hit = any(x<=r for r,x in enumerate(sorted(p),1))
        assert hit == reject(p,(1,1,1,1))
        tally += M[i-1][j-1]*M[k-1][l-1]*hit
        if reject((k,l),(1,1)):
            count = 75
        else:
            x = 1 + maximal((k,l),(1,1),1)
            z = 2 + maximal((k,l),(1,1),2)
            count = 30*x+prefix(z,z)-2*prefix(x,z)
        if i==j==1:
            check += count*M[k-1][l-1]
    assert tally==check==4525
    print('Pair composition:', tally,'/ 5625 =',Q(tally,5625), 'excess', Q(tally,5625)-Q(4,5))
if __name__=='__main__':
    single()
    pair()
