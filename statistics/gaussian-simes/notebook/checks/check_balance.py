"""Cross-check of both sums of the signed matrix in 81 for 3 planar directions.
Floating point, separate quadratures for the rows, columns and actual matrix.
The last test uses exact rational lengths for note 82."""
from itertools import combinations
from math import pi,asin
from fractions import Fraction as Q
from numpy.polynomial.legendre import leggauss
from scipy.special import erfcx,ndtr,ndtri
from scipy.integrate import quad_vec
import numpy as np
from boundary_probe import incoming


def poly(w):
    return [(s,sum(w[i] for i in s)) for k in range(1,len(w)+1)
            for s in combinations(range(len(w)),k)]


def matrix(a,t):
    m=len(a)
    ans=np.zeros((m,m))
    rules=poly(t)
    grid=np.unique([r for _,r in rules])
    level=grid[-1]
    values=-ndtri(grid/2)
    nodes,weights=leggauss(40)
    for j in range(m):
        co=np.cos(a-a[j])
        si=np.sin(a-a[j])
        for r,y in zip(grid,values):
            cuts=[-11.,11.]
            for i in range(m):
                if i!=j:
                    cuts.extend((np.r_[-values,0,values]-co[i]*y)/si[i])
            cuts=np.unique(np.clip(cuts,-11,11))
            width=np.diff(cuts)/2
            u=((cuts[1:,None]+cuts[:-1,None])/2+width[:,None]*nodes).ravel()
            dens=(width[:,None]*weights).ravel()*np.exp(-(y*y+u*u)/2)/np.sqrt(2*pi)
            z=co+np.zeros((len(u),m))
            z[:]=co*y+si*u[:,None]
            p=2*ndtr(-abs(z))
            for before in (False,True):
                p[:,j]=np.nextafter(r,np.inf) if before else r
                q=(p>level)*t
                q/=np.maximum(1e-200,q.sum(axis=1,keepdims=True))
                flux=np.zeros(len(u))
                for i in range(m):
                    if i==j: continue
                    W=np.zeros(len(u))
                    for S,v in rules:
                        if i in S:
                            ok=np.ones(len(u),bool)
                            for k in S:
                                if k!=i:ok &= p[:,k]<=v
                            W[ok]=np.maximum(W[ok],v)
                    gain=1/np.maximum(p[:,i],W)-1/np.maximum(p[:,i],level)
                    flux+=co[i]*t[i]*np.sign(z[:,i])*erfcx(abs(z[:,i])/np.sqrt(2))*gain
                ans[j]+=(1 if before else -1)*((dens*flux)@q)
    return ans


def angles_accept(a,t):
    m=len(a)
    rules=poly(t)
    alpha=rules[-1][1]
    cuts=[0,pi]
    y=np.stack((np.cos(a),np.sin(a)),axis=1)
    lines=[y[i]/-ndtri(v/2) for s,v in rules for i in s]
    for u,v in combinations(lines,2):
        for h in (u,u-v,u+v):
            cuts.append(np.arctan2(h[0],-h[1])%pi)
    def f(theta):
        c=np.maximum(abs(np.cos(theta-a)),1e-100)
        order=np.argsort(-c)
        cum=t[order].cumsum()
        reject=np.max(np.exp(-0.5*(ndtri(cum/2)/c[order])**2))
        end=np.maximum(reject,np.exp(-.5*(ndtri(alpha/2)/c[order])**2))
        rate=-np.diff(np.r_[1,end])
        v=np.zeros(m)
        v[order]=np.cumsum(rate/np.cumsum(t[order][::-1])[::-1])
        return v*t/pi
    vals=quad_vec(f,0,pi,points=np.unique(cuts),epsabs=1.e-12,epsrel=1.e-12,limit=3000)[0]
    return vals-(1-alpha)*t/alpha


def compare(a,t):
    P=matrix(a,t)
    col=angles_accept(a,t)
    row=[]
    for j in range(3):
        idx=[j]+[i for i in range(3) if i!=j]
        theta=(a[idx[1:]]-a[j])%pi
        row.append(incoming(t[None,idx],theta[None,:],64)[0])
    return max(abs(P.sum(axis=0)-col)),max(abs(P.sum(axis=1)-row))


def length():
    checks=0
    for l in range(-100,101):
        s=Q(l,11)
        for u in range(51):
            h=Q(u,9)
            edges=sorted(set([-1,1,s-1,s+1,-1-h,1+h]))
            size=0
            for x,y in zip(edges,edges[1:]):
                m=(x+y)/Q(2)
                if (abs(m)<1 or abs(m-s)<1) and abs(m)<1+h:
                    size+=y-x
            assert size==2+max(0,min(abs(s),h)-max(0,abs(s)-2))
            checks+=1
    print("82. Rational interval intersections",checks)


if __name__=='__main__':
    length()
    rg=np.random.default_rng(7289)
    results=[]
    for k in range(8):
        a=rg.uniform(0,pi,3)
        t=rg.dirichlet([2,2,2])*rg.uniform(.02,.98)
        results.append(compare(a,t))
    for s in (.1,.015,.003):
        a=np.array([0,asin(s*s),3*pi/4])
        t=np.full(3,2*ndtr(-s)/3)
        results.append(compare(a,t))
    print("81. Floating only, models",len(results))
    print("max compared with angular columns",np.max(results,axis=0)[0])
    print("max compared with directed rows",np.max(results,axis=0)[1])
    assert np.max(results)<1e-8
