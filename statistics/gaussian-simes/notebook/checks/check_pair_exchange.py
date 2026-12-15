"""Exact checks of the finite exchange identity and total mass in Note 1029."""
from collections import defaultdict
from itertools import product, combinations_with_replacement
from math import factorial
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def evaluate(d,x,y,s):
    n=len(s)
    total=x+y+sum(s)
    assert total<d
    states=d**n
    bins=range(1,d+1)
    # Direct counts from sorting, conditional on the two bin indices.
    hits=[[0]*d for _ in bins]
    slopes=[0]*(d-sum(s))
    for p in product(bins,repeat=n):
        rest=list(zip(p,s))
        ordered=sorted(rest)
        for a in range(len(slopes)):
            cumulative=q=a
            for point,mass in ordered:
                cumulative+=mass
                if point<=cumulative:
                    q=cumulative
            slopes[a]+=q
        for i,row in enumerate(hits,1):
            for j in bins:
                mass=0
                for point,z in sorted(rest+[(i,x),(j,y)]):
                    mass+=z
                    if point<=mass:
                        row[j-1]+=1
                        break

    # Compute d^n b_AB and d^n b_AB xy/(uv) by integer operations.
    scale=0
    weights=defaultdict(int)
    for choices in product(range(3),repeat=n):
        u=x+sum(z for z,c in zip(s,choices) if c==1)
        v=y+sum(z for z,c in zip(s,choices) if c==2)
        w=u+v
        num=(u**choices.count(1)*v**choices.count(2)
             *(d-w)**choices.count(0)*(d-total))
        b,rem=divmod(num,d-w)
        assert not rem
        scale+=b
        a,rem=divmod(b*x*y,u*v)
        assert not rem
        weights[u,v]+=a

    # Symmetric polynomial, increments of E Q, and collision bound.
    elem=[1]+[0]*n
    for z in s:
        for k in range(n,0,-1):
            elem[k]+=z*elem[k-1]
    assert scale==sum(factorial(k)*e*d**(n-k) for k,e in enumerate(elem))
    assert all(b-a==scale for a,b in zip(slopes,slopes[1:]))
    delta=1-Q(sum(s),d)
    assert 0<=1/delta-Q(scale,states)<=Q(sum(z*z for z in s),d*d)/delta**3

    # The sum of direct and correction arrays must be additive in
    # row and column. This checks every coupling with uniform marginals.
    matrix=[]
    for i,row in enumerate(hits,1):
        data=[]
        for j in bins:
            correction=0
            for (u,v),a in weights.items():
                w=u+v
                correction+=a*((i<=u and j<=w)+(i<=w and j<=v)
                               -(i<=w and j<=w))
            data.append(row[j-1]+correction)
        matrix.append(data)
    assert sum(matrix[i][i] for i in range(d))==states*total
    assert all(matrix[i][j]+matrix[0][0]==matrix[0][j]+matrix[i][0]
               for i in range(d) for j in range(d))
    return states*d*d,3**n,(d-1)**2


if __name__ == "__main__":
    counts=[0,0,0,0]
    for d in [5,7,9,10]:
        for n in range(5):
            for s in combinations_with_replacement(range(1,d),n):
                if sum(s)+2>=d or (n==4 and d>7 and max(s)>1):
                    continue
                for x in range(1,d-sum(s)-1):
                    for y in range(1,d-sum(s)-x):
                        out=evaluate(d,x,y,s)
                        counts=[a+b for a,b in zip(counts,(1,)+out)]
        print(f"grid {d}, cumulative mass configurations {counts[0]}")
    # A large unbalanced pair with a small exterior.
    for x,y,s in [(1,61,(1,)),(60,1,(2,))]:
        out=evaluate(64,x,y,s)
        counts=[a+b for a,b in zip(counts,(1,)+out)]
    print("Configurations, sorted cells, assignments and independent rectangle checks")
    print(*counts)
    print("Both identities and the collision bound passed in exact arithmetic.")
    print("The asymptotic estimates require analytic proofs.")
