"""Finite exact identities for notes 07/08, no simulation and no inference about limits."""
from math import factorial, prod
from itertools import product
from fractions import Fraction as F

def check(value,*what):
    if not value:
        raise AssertionError(what)

def last(counts,d):
    r=0
    acc=0
    for j,x in enumerate(counts,1):
        acc+=x
        if acc>=j-d:
            r=j
    return r

def insertion():
    count=0
    for K in range(2,8):
        for x in product(range(4),repeat=K):
            a,b=last(x,1),last(x,2)
            for i in range(K):
                y=list(x)
                y[i]+=1
                check(last(y,1)==(b if i<b else a),'time change',K,x,i)
                count+=1
    print('PASS 08.2  insertion into count paths:', count)

def formal():
    # For a finite number of bins the derivative of E[1{T=r}]
    # is a sum of coefficients of e^{-Kx} x^k. Verify each coefficient
    # directly, without taking logarithms or invoking real arithmetic.
    total=0
    for K in range(2,7):
        D=9
        coeff=[[0]*(K+1) for _ in range(D+2)]
        diff=[[0]*(K+1) for _ in range(D+1)]
        fact=[factorial(j) for j in range(D+2)]
        def paths(n,remaining):
            if not n:
                yield ()
                return
            for j in range(remaining+1):
                for tail in paths(n-1,remaining-j):
                    yield (j,)+tail
        for x in paths(K,D+1):
            k=sum(x)
            a=last(x,1)
            b=last(x,2)
            ways=fact[k]//prod(fact[j] for j in x)
            coeff[k][a]+=ways
            if k<=D:
                diff[k][b]+=ways*b
                diff[k][a]-=ways*b
        for k in range(D+1):
            for j in range(1,K+1):
                check(coeff[k+1][j]-K*coeff[k][j]==diff[k][j],K,k,j)
                total+=1
    print('PASS 08.2  Poisson derivative coefficients:',total)

def covariance():
    # Exact rational surrogate values with within-group correlation positive.
    for n in range(3,14):
        m=3*n
        rho=F(n+1,2*n)
        a=(n*rho-1)/(n-1)
        b=-rho/2
        R=[[F(1) if i==j else (a if i//n==j//n else b) for j in range(m)] for i in range(m)]
        check(all(sum(row)==0 for row in R),'null direction')
        for g in range(3):
            # Within-group contrasts.
            for j in range(1,n):
                for i,row in enumerate(R):
                    e=int(i==n*g)-int(i==n*g+j)
                    check(row[n*g]-row[n*g+j]==(1-a)*e,'within')
        for g in [1,2]:
            for i,row in enumerate(R):
                check(sum(row[:n])-sum(row[g*n:(g+1)*n])==F(3*n,2)*rho*(int(i//n==0)-int(i//n==g)),'groups')
        # Each row in the limit has 1/3 of the pairs at q, 2/3 at -q/2.
        check(F(1,3)+F(2,3)*F(-1,2)**2==F(1,2))
    print('PASS 07.1  singular covariance and spectra: group sizes 3..13')

if __name__=='__main__':
    covariance()
    insertion()
    formal()
