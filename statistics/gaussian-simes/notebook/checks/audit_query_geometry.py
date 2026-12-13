"""Finite checks for Notes 277, 278 and 282. No third-party packages."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, isqrt


def insertions():
    # Three original queries. Track each inserted variable by a column
    # of twice its coefficient in the basis vectors. A repeated reference
    # does not imply membership in the same original group.
    counts = [0]*6
    def visit(groups, rows, d):
        counts[d]+=1
        for g in range(3):
            same = [r for i,r in enumerate(rows) if groups[i]==g]
            for col in zip(*same):
                changes = [y-x for x,y in zip(col,col[1:])]
                assert 0<=min(col)<=max(col)<=2
                assert all(a>=0 for a in changes)
                assert sum(changes)<=2
                assert sum(a>0 for a in changes)<=2
        if d==5:
            return
        for i in range(len(rows)):
            for z in (0,1,2):
                y = tuple(row+((0 if l<i else z if l==i else 2),)
                          for l,row in enumerate(rows))
                visit(groups[:i+1]+(groups[i],)+groups[i+1:],
                      y[:i+1]+(rows[i]+(2,),)+y[i+1:],d+1)
    visit((0,1,2),((),(),()),0)
    print("insertion histories by depth",*counts)


def maximum():
    # Allow ties in p, masses and bases. Include zero exterior multiplier.
    tests, nested = 0,0
    for t in ((1,1,1),(1,3,8),(9,2,3)):
        sums=[sum(t[i] for i in range(3) if s>>i&1) for s in range(8)]
        for p in product((1,2,4,5,8,11,17),repeat=3):
            for lam in (0,1,2):
                def C(a,U=7):
                    result = 0
                    for s in range(8):
                        if not s&~U and all(p[i]<=a+lam*sums[s] for i in range(3) if s>>i&1):
                            result |= s
                    return result
                prev=0
                for a in (1,2,4,5,9):
                    orig=C(a)
                    assert not prev&~orig
                    for j in range(3):
                        U=7^(1<<j)
                        plus=C(a+lam*t[j],U)
                        minus=C(a,U)
                        add=p[j]<=a+lam*(t[j]+sums[plus])
                        assert orig==((plus|1<<j) if add else minus)
                        tests+=1
                    assert C(a,C(a+2))==orig
                    nested+=1
                    prev=orig
    print("one-coordinate identities, nested restrictions",tests,nested)


def choices():
    cases=0
    for L,H in product((1,F(3,2),2,4,8),(1,2,9,17)):
        U=1+L
        M=8*L+10
        eps=F(1,32*U)
        g=eps/(32*(2+isqrt(H)+1))
        h=F(1,32)
        def choose(x):
            return 1+floor((x/g)**2)
        K=3+max(ceil(4*U*H),2*choose(M+2),ceil(2*(M+2)/h))
        Q=M+L*K+3
        D=1+max(2*choose(Q),ceil(2*Q/h))
        A=choose(2*Q)
        P=5*U*(D+1)
        J=2+2*choose(2*Q+U+P)
        n=ceil(L/h)+1
        N=A*J*n*(1+2*J)**n
        k0=A+N+D+J+5
        delta=min(eps/(8*k0),F(1,2*U*K*K),F(1,100*U))
        assert g*g*K>2*(M+2)**2 and h*K>2*(M+2)
        assert g*g*D>2*Q**2 and h*D>2*Q
        assert g*g*A>4*Q**2 and g*g*((J-1)//2)>(2*Q+U+P)**2
        assert k0*delta<=eps/8 and K*K*U*delta<=F(1,2)
        assert n*h>L and U*eps<F(1,2) and 3*(1-U*eps)>2
        assert M>4+4*L and M-6*L>2+2*L and K>2+4*U*H
        cases+=1
    print("rational parameter choices",cases)


if __name__=="__main__":
    maximum()
    insertions()
    choices()
