"""Enclose finite regression examples by angle-cell interval arithmetic.
Dependency python-flint 0.9.0. No sampling is used. See note 11.
"""
from itertools import combinations
from math import comb
from flint import arb,ctx
import sys

def check(ok,*msg):
    if not ok:raise ArithmeticError(msg)

def enclose(angles,counts,alpha,extra,n):
    # Each nonempty subset may certify rejection. extra is 0 or 1
    # independent p-values with one unit each.
    m=sum(counts)+extra
    step=alpha/m
    z2={j:(1-step*j).erfinv()**2 for j in range(1,m+1)}
    groups=[]
    for l in range(1,len(counts)+1):
        for S in combinations(range(len(counts)),l):
            groups.append((S,sum(counts[i] for i in S)))
    width=arb.pi()/n
    total=arb(0)
    for k in range(n):
        x=width*arb(k+.5,.5) # ball covers the entire angular cell
        c=[(x-a).cos()**2 for a in angles]
        h=arb(0)
        if extra:
            shifted=[arb(0) for _ in range(m+1)]
        def radial(j,d):
            # May vanish exactly inside a cell. Enclose by monotonicity.
            if d>0:
                return (-z2[j]/d).exp()
            hi=d.upper()
            if hi<=0:return arb(0)
            return arb(0).union((-z2[j]/hi).exp())
        for S,j in groups:
            d=c[S[0]]
            for i in S[1:]:
                d=d.min(c[i])
            h=h.max(radial(j,d))
            if extra:
                shifted[j+1]=shifted[j+1].max(radial(j+1,d))
        if extra:
            # Outside [0,alpha] the independent test cannot be used.
            # Over ((l-1)*step,l*step], subsets of total size >=l count.
            val=(1-alpha)*h+step
            for l in range(m,1,-1):
                h=h.max(shifted[l])
                val+=step*h
        else:
            val=h
        total+=val
    return total/n

def merge():
    # M is the common scale for a pair tail. Operate on the ratio to M.
    m=40
    b=arb(10)**6
    rho=arb(1)/100
    s=1/(1+rho)
    sm=1/(1-rho)
    M=(1+rho)**2/((arb.pi()*(1-rho**2).sqrt())*b**2)*(-s*b*b).exp()
    check((2-2/b**2).exp()>3 and (5-arb(25)/(2*b**2)).exp()>m,"Mills range")
    def J(a,d):
        weight=(arb(a*d)**s)
        lo=weight*(-8/b**2).exp()*(1-8/b**2)
        hi=weight*(8/b**2).exp()+(5-(sm-s)*b*b).exp()
        return lo.union(hi)
    def D(a,d):
        return J(a,a+d)+J(a+d,d)-J(a+d,a+d)
    triples=8*comb(m,3)*(-3*(b-5/b)**2/(2*(1+2*rho))).exp()
    err=(1+m+comb(m,2))*triples/M
    check(err<arb(1)/10**20,'triple bound',err)
    remainder=(-err).union(err)
    original=comb(m,2)*D(1,1)+remainder
    after=comb(m-2,2)*D(1,1)+(m-2)*D(2,1)+remainder
    print('merge: deficits in units of M, increase',original,after,after-original)
    check(original>0 and after-original>arb(1)/50,'merge',after-original)
    print('PASS 11 section 1. m=40, |rho|=1/100, alpha=80*Phi(-10^6)')

def main(n):
    ctx.prec=100
    merge()
    half=arb.pi()/2
    alpha=arb(9)/10
    d=arb(1)/20
    x=[-d,d,half-d,half+d]
    a=enclose(x,[2,2,2,2],alpha,0,n)
    b=enclose(x,[1,2,2,2],alpha,0,n)
    print('delete: F8, F7, F8-F7',a,b,a-b,flush=True)
    check(alpha>a and a-b>arb(2)/10000,'deletion',a,b)
    y=[0,arb.pi()/3,2*arb.pi()/3]
    a=enclose(y,[3,3,3],alpha,0,n)
    b=enclose(y,[2,3,3],alpha,1,n)
    print('independent replacement: F9, replacement, difference',a,b,a-b,flush=True)
    check(alpha>a and a-b>arb(15)/100000,'independent replacement',a,b)
    print('PASS 11 sections 2 & 4. Every cell enclosed. Cells per integral:',n)

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 65536)
