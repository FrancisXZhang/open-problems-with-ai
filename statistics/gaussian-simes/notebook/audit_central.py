"""Rational checks for the non-Gaussian constructions in 57."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def recurrence(h):
    vals=[Q(1)]
    for j,v in enumerate(h,1):
        vals.append(sum((-1)**(k+1)*comb(j,k)*v**k*vals[j-k] for k in range(1,j+1)))
    return vals

def polynomial_example():
    # Integrate the monomials in 1-v separately over the four p-value intervals.
    bounds=[Q(0),Q(1,6),Q(2,6),Q(3,6),Q(1)]
    masses=[]
    for l,r in zip(bounds,bounds[1:]):
        def power(k):
            return ((1-l)**(k+1)-(1-r)**(k+1))/(k+1)
        masses.append(Q(15,8)*(power(0)-2*power(2)+power(4))-power(0))
    assert sum(masses)==0
    lengths=[b-a for a,b in zip(bounds,bounds[1:])]
    total=reject=Q(0)
    for i,j,k in product(range(4),repeat=3):
        p=lengths[i]*lengths[j]*lengths[k]+masses[i]*masses[j]*masses[k]/1000
        assert p>0
        total+=p
        if any(v<=idx for idx,v in enumerate(sorted([i,j,k]))):
            reject+=p
    h=[sum(masses[j:]) for j in (1,2,3)]
    assert total==1
    assert h==[Q(3245,20736),Q(85,324),Q(75,256)]
    assert reject-Q(1,2)==-recurrence(h)[-1]/1000==Q(3540625,1019215872000)
    assert Q(152,999)+Q(192,999**2)<Q(153,1000)
    print("m=3 polynomial example, 64 cells, total",total)
    print("rejection probability",reject,"excess",reject-Q(1,2))

def step_examples():
    count=0
    for m in range(3,21):
        for a in [Q(1,10**4),Q(1,20),Q(1,3),Q(1,2),Q(7,10),Q(999,1000)]:
            t=a/m
            c=(m-1 if m%2 else m-2)*t
            h=[min(i*t,c*(1-i*t)/(1-c)) for i in range(1,m+1)]
            B=recurrence(h)
            assert recurrence([1-i*t for i in range(1,m+1)])[-1]==1-a
            assert all(b==0 for b in B[2:int(c/t)+1])
            if m%2:
                exact=-h[-1]**(m-1)*(a-h[-1])
            else:
                exact=h[-1]**(m-1)*(a-h[-1])-m*h[-1]*h[-2]**(m-2)*((m-1)*t-h[-2])
            assert B[m]==exact<0
            count+=1
    print("step construction recurrence",count,"parameter pairs passed")
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions are needed.")
    polynomial_example()
    step_examples()
