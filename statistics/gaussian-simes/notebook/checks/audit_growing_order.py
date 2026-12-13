"""Integer cell tests of the variable-order truncation. Standard library only."""
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from collections import Counter

def check(m):
    """p in step-size units. m+1 stands for any value beyond the last step."""
    count=trials=tail=overflow=cube=0
    for values in combinations_with_replacement(range(1,m+2),m):
        count+=1
        # Number of nonrejecting subsets through a given index.
        good=[1]+[0]*m
        for i,p in enumerate(values,1):
            for j in range(min(p-1,i),0,-1):
                good[j]+=good[j-1]
        successes=[comb(m,j)-good[j] for j in range(m+1)]
        coeff=[sum((-1)**(k-j)*comb(m-j,k-j)*successes[j] for j in range(1,k+1))
               for k in range(m+1)]
        assert sum(coeff)==successes[m]==int(any(p<=j for j,p in enumerate(values,1)))
        if values[-1]<=m:
            multiplicity=factorial(m)//prod(factorial(c) for c in Counter(values).values())
            cube+=multiplicity*coeff[-1]
        for k in range(2,m+1):
            n=sum(p<=k for p in values)
            large=any(values[j-1]<=j for j in range(k,m+1))
            value=successes[m]-sum(coeff[:k])
            assert abs(value)<=large+(1+3**k)*comb(n,k)
            if n<k:
                assert sum(coeff[:k])==int(any(values[j-1]<=j for j in range(1,n+1)))
            trials+=1
            tail+=int(n<k and value!=0)
            overflow+=int(n>=k and value!=0)
    assert count==comb(2*m,m) and cube==0
    print('m',m,'sorted cells',count,'cutoffs',trials,'late',tail,'overflow',overflow,'corner integral',cube)
    return count,trials

def matchings():
    # Cover by endpoints of a greedy maximal matching suffices.
    m=6
    edges=[(1<<i)|(1<<j) for i in range(m) for j in range(i)]
    for graph in range(1<<len(edges)):
        endpoints=[]
        for j,e in enumerate(edges):
            if graph>>j&1 and not e & sum(endpoints):
                endpoints.append(e)
        covered=sum(endpoints)
        assert covered.bit_count()==2*len(endpoints)
        assert all(e&covered for j,e in enumerate(edges) if graph>>j&1)
        assert graph.bit_count()<=2*m*len(endpoints)
    print('graphs on six labelled vertices',1<<len(edges))

if __name__=='__main__':
    results=[check(m) for m in range(2,10)]
    print('total cells and cutoffs',*map(sum,zip(*results)))
    matchings()
