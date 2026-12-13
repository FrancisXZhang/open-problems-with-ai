"""Finite algebra in 64-66. Censoring and forced sets are tested on integer grids.
Analytic integration by parts, probabilistic estimates and limits require separate proof.
"""
from itertools import product,combinations
from fractions import Fraction as Q
from math import comb

def sets(n):
    return [ix for k in range(1,n+1) for ix in combinations(range(n),k)]

def mass(t,S):
    return sum(t[i] for i in S)

def reject(p,t):
    return any(x<=sum(a for y,a in zip(p,t) if y<=x) for x in p)

def test(t,a,k,N):
    # first a items are variable, the rest are fixed for the grid reduction
    n=len(t)
    assert sum(t)<N and 0<k<N
    var,ext=sets(a),sets(n-a)
    tv,te=t[:a],t[a:]
    count=collapsed=0
    for r in product(range(1,N+1),repeat=n-a):
        r=tuple(x if x<=k else N for x in r)
        base=reject(r,te)
        points=[]
        for A in var:
            h=mass(tv,A)
            w=max([h]+[h+mass(te,B) for B in ext if max(r[i] for i in B)<=h+mass(te,B)])
            points.append((A,min(w,k)))
        assert len(set(x[1] for x in points))<=2**a-1
        grid=sorted(set([u for _,u in points]+[N]))
        cells={}
        for p in product(range(1,N+1),repeat=a):
            count+=1
            capped=tuple(x if x<=k else N for x in p)
            truth=reject(capped+r,t)
            pred=base or any(max(p[i] for i in A)<=u for A,u in points)
            key=tuple(next(u for u in grid if u>=x) for x in p)
            if key not in cells:
                cells[key]=truth
                collapsed+=1
            assert truth==pred==cells[key]
    return count,collapsed

def signs(p,t):
    # Test 64 triple differences AND 66 exact signed comparison to a merge.
    I=sets(len(t)-2)
    N=sum(t)+1
    def q(h):
        return max([h]+[h+mass(t[2:],A) for A in I if max(p[2:][i] for i in A)<=h+mass(t[2:],A)])
    U,V,W=q(t[0]),q(t[1]),q(t[0]+t[1])
    A=not reject(p[2:],t[2:])
    diff=reject(p,t)-reject((p[0],*p[2:]),(t[0]+t[1],*t[2:]))
    assert diff==int(A and p[0]>W and p[1]<=V)-int(A and U<p[0]<=W and p[1]>W)
    H=sum(t[:3])
    K=max([H]+[H+mass(t[3:],B) for B in sets(len(t)-3)
                    if max(p[3:][l] for l in B)<=H+mass(t[3:],B)])
    if max(p[:3])>K:
        contrast=0
        for mask in range(8):
            new=tuple(N if mask&(1<<i) else x for i,x in enumerate(p))
            contrast+=(-1)**mask.bit_count()*reject(new,t)
        assert contrast==0
        return 1
    return 0

def derivatives():
    # Conditional characteristic function with indeterminate z derivative D.
    import sympy as s
    u,v,x,y,z=s.symbols("u v x y z")
    kernel=s.exp(-(u*x+v*y)*z-(u*u+v*v)*z*z/2)
    direct=s.diff(kernel,u,2,v,2)/kernel
    def twice(a,t):
        return (a*a-1)*z**2+2*t*a*z**3+t*t*z**4
    assert s.simplify(direct-twice(x,u)*twice(y,v))==0
    print("mixed derivative polynomial: exact equality")

def main():
    if not __debug__:raise RuntimeError("Assertions are needed.")
    cases=[((1,1,1,1),3,3,6),((1,2,1,1,1),4,4,7),((1,1,2,1,1),3,5,8),
           ((1,1,1,1,1,1),4,4,7)]
    rows=[test(*args) for args in cases]
    print("censored decisions and grid cells",*map(sum,zip(*rows)))
    n=z=0
    for t in [(1,1,1),(1,2,1,2),(2,1,1,1,1)]:
        for p in product(range(1,sum(t)+2),repeat=len(t)):
            n+=1
            z+=signs(p,t)
    print("merge identities",n,"vanishing triple differences",z)
    assert 1-Q(1,8)-Q(2,64)>8*Q(5,64)
    assert Q(18,7)*Q(9,10)>Q(9,4)
    assert Q(".92")**2>Q(7,9)
    assert Q(".02")**2>Q("0.0001")
    assert Q(".99")-Q(".94")*Q(".05")>=Q(".94")
    assert Q(".94")**2-Q(1,2)>Q(".0001")
    print("rational exponent margins: pass")
    derivatives()

if __name__=="__main__":main()
