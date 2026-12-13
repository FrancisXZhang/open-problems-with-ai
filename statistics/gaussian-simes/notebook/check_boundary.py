"""Floating cross-checks for the exact formulas of 79--80. No rigorous numerical bounds."""
from itertools import combinations
from math import pi, sqrt, asin, exp
from scipy.special import ndtr, ndtri, erfcx
from scipy.integrate import quad
import numpy as np
from boundary_probe import incoming

def comparison(angles,t):
    a=np.array(angles)
    t=np.array(t)
    row=[]
    for j in range(3):
        idx=[j]+[i for i in range(3) if i!=j]
        relative=(a[idx[1:]]-a[j])%pi
        row.append(incoming(t[None,idx],relative[None,:],64)[0])
    # Independent polar quadrature. The radial cutoff is the maximum of the
    # worst normalized projection on each subset, split at projection crossings.
    direction=np.stack((np.cos(a),np.sin(a)),axis=1)
    groups=[]
    candidates=[]
    for k in range(1,4):
        for s in combinations(range(3),k):
            z=-ndtri(sum(t[j] for j in s)/2)
            vs=[direction[j]/z for j in s]
            groups.append(vs)
            candidates+=vs
    points=[0,pi]
    for v,w in combinations(candidates,2):
        for r in (v,w+v,w-v):
            points.append(np.arctan2(r[0],-r[1])%pi)
    def radial(theta):
        c=np.cos(theta)
        s=np.sin(theta)
        best=max(min(abs(x*c+y*s) for x,y in g) for g in groups)
        return exp(-.5/(best*best))/pi
    direct=t.sum()-quad(radial,0,pi,points=sorted(set(points)),epsabs=5e-14,
                        epsrel=5e-14,limit=500)[0]
    return row,direct

def main():
    print("Floating only. a, C_0, C_1, C_2, alpha-F (angle), absolute difference")
    peak=0
    for a in [.1,.03,.01,.003,.001,.0003]:
        t=2*ndtr(-a)/3
        r,d=comparison([0,asin(a*a),3*pi/4],[t]*3)
        err=abs(sum(r)-d)
        peak=max(peak,err)
        print(*(f"{x:.12g}" for x in [a,*r,d,err]))
    # integrand in 80(2), rewritten using erfcx for stability
    def limit(y):
        q=2*ndtr(-y/sqrt(2))
        return -exp(-y*y/2)*erfcx(y/2)*min(2,1/q-1)/(6*sqrt(pi))
    ans=quad(limit,0,15,points=[-sqrt(2)*ndtri(1/6)],epsabs=1e-14)[0]
    print("limit in 80(2), numerical, cut at 15:",ans)
    rg=np.random.default_rng(329)
    for _ in range(32):
        v=rg.uniform(0,pi,3)
        t=rg.dirichlet([2,2,2])*rg.uniform(.02,.98)
        r,d=comparison(v,t)
        peak=max(peak,abs(sum(r)-d))
    print("largest absolute discrepancy across 38 models",peak)
    assert peak<1e-8

if __name__=="__main__": main()
