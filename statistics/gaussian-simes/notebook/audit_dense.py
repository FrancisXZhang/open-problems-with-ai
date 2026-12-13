"""Exact checks of finite identities in 01-dense.md, Python standard library.
Run with python3 guard.py -- python3 audit_dense.py. This does not check the
analytic inequalities or imply the conjecture. Grid categories 1..m are the
first Simes cutoff met, and m+1 represents p > alpha. Each category includes
its right endpoint. Counts exhaust possible ties.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod
from collections import Counter
from time import monotonic

def check(c, label, *data):
    if not c:
        raise AssertionError((label, data))

def rank(b, k, force=0):
    for r in range(k, 0, -1):
        if sum(v <= r for v in b) + force >= r:
            return r
    return 0

def shares(b, k):
    out = F(0)
    for i, val in enumerate(b):
        # Set one p-value to zero by adding it to a fresh sorted list.
        ordered = sorted([0, *b[:i], *b[i+1:]])
        s = max(j for j, x in enumerate(ordered[:k], start=1) if x <= j)
        if val <= s:
            out += F(1, s)
    return out

def mult(b):
    return factorial(len(b)) // prod(factorial(i) for i in Counter(b).values())

def grid_checks(max_m=7):
    cases = 0
    for m in range(2, max_m+1):
        for k in range(2, m+1):
            # Homogeneous symmetric polynomial for E G_K in the independent
            # case. Given j p-values <= alpha, their bins are uniform 1..m.
            u = [F(0)]*(m+1)
            for b in combinations_with_replacement(range(1,m+2), m):
                R=rank(b,k)
                y=shares(b,k)
                expected = F(sum(v<=R for v in b),R) if R else 0
                check(y==expected, 'capped share',b,k)
                event = int(any(v<=r for r,v in enumerate(b,1)))
                check(y+int(any(v<=r for r,v in enumerate(b,1) if r>k))>=event,
                      'tail upper bound',b,k)
                if k==m:
                    telescoped=sum((F(sum(v<r for v in b),r-1)-
                                    F(sum(v<=r for v in b),r)) for r in range(2,R+1))
                    check(telescoped==b.count(1)-event, '03 rank decomposition',b)
                    check(y==event, 'full share',b)
                n1,n2=b.count(1),b.count(2)
                hits=m-b.count(m+1)
                est=n1+comb(n2,2)-comb(n1,2)
                check(abs(event-est)<=7*comb(hits,3), 'pair truncation',b)
                u[hits]+=mult(b)*y
                cases+=1
            for j, total in enumerate(u):
                check(total==F(j,m)*comb(m,j)*m**j, 'independent polynomial',m,k,j)
    print('PASS 1,8  capped shares, ties, independence, pair residual:',cases,'grid cases')

def pair_checks(max_m=7):
    cases = 0
    for m in range(2,max_m+1):
        for k in range(2,m+1):
            # Indicators for two selected coordinates. Test the quadratic form
            # on a basis and all sums of two basis vectors by polarization.
            for other in combinations_with_replacement(range(1,m+2),m-2):
                u,v=rank(other,k,1),rank(other,k,2)
                check(1<=u<=v<=k, 'forced ranks',m,k,other)
                mat=[[F(int(i<=v and j<=v),v) +
                      F(int(i<=u and j>v),u) for j in range(1,m+2)]
                     for i in range(1,m+2)]
                for i,j in product(range(1,m+2),repeat=2):
                    z=rank(other+(j,),k,1)
                    check(F(int(i<=z),z)==mat[i-1][j-1], 'single share',other,i,j)
                # h(a*t) is represented by a formal symbol h_a.
                for i,j in combinations_with_replacement(range(1,m+1),2):
                    inc={}
                    for h in [i,j]:
                        inc[h]=inc.get(h,0)+1
                        inc[h+1]=inc.get(h+1,0)-1
                    lhs=sum(w*z*mat[h-1][g-1] for h,w in inc.items() for g,z in inc.items())
                    hu,hv=int(u==i)+int(u==j),int(v==i)+int(v==j)
                    rhs=hv*(F(hv,v)-F(hu,u))
                    check(lhs==rhs, 'second derivative',m,k,other,i,j)
                    cases+=1
    print('PASS 2    single-edge coefficients by exact polarization:',cases,'identities')

def jump_checks(max_m=6):
    cases=0
    for m in range(2,max_m+1):
        for k in range(2,m+1):
            for j in range(m):
                signs=list(product((0,1),repeat=j))
                for loc in combinations_with_replacement(range(1,k+1),j):
                    for rest in combinations_with_replacement(range(1,k+2),m-1-j):
                        values=Counter()
                        for bits in signs:
                            b=rest+tuple(v+bit for v,bit in zip(loc,bits))
                            values[rank(b,k,1)]+=(-1)**sum(bits)
                        for r in range(1,k+1):
                            ell=max((r,)+loc)
                            hits=sum(v<=ell for v in rest)
                            check(not values[r] or hits>=ell-1-j, 'jump support',rest,loc,r)
                            cases+=1
    print('PASS 4    mixed-jump support:',cases,'checks')

def tail_checks():
    # All graphs on u vertices through u=6. Verify both counting steps
    # independently of any Gaussian approximation.
    cases=0
    for u in range(3,7):
        edges=list(combinations(range(u),2))
        masks={j:[sum(1<<i for i,(s,t) in enumerate(edges) if s in T and t in T)
                  for T in combinations(range(u),j)] for j in range(2,u+1)}
        for bad in range(1<<len(edges)):
            count=bad.bit_count()
            for q in range(2,u+1):
                if 2*count*q*(q-1)<=u*(u-1):
                    check(2*sum(not (bad&mask) for mask in masks[q])>=comb(u,q),
                          'good tuples',bad,q)
                else:
                    for p in range(2,q+1):
                        marked=sum((bad&mask).bit_count() for mask in masks[p])
                        check(2*q*(q-1)*marked>=u*(u-1)*comb(u-2,p-2),
                              'marked tuples',bad,q,p)
                cases+=1
    print('PASS 7    graph dichotomy:',cases,'checks')

if __name__=='__main__':
    start=monotonic()
    grid_checks()
    pair_checks()
    jump_checks()
    tail_checks()
    print('Time %.1fs'%(monotonic()-start))
