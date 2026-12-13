"""Numerical cross-checks of Note 29 with three tests. Floating point only."""
import numpy as np
from math import pi, sqrt
from scipy.special import ndtr, ndtri, roots_legendre
from itertools import combinations
from functools import lru_cache

def z(q):
    return -ndtri(q/2)

def faces(R,t,details=False):
    """Return the weight Hessian and the derivative wrt each off-diagonal entry."""
    H=np.zeros((3,3));B=np.zeros((3,3)); E=np.eye(3)
    for i,j in combinations(range(3),2):
        k=3-i-j
        r=R[i,j]; d=1-r*r
        rc=(R[i,k]-r*R[j,k])/d
        sc=(R[j,k]-r*R[i,k])/d
        v=1-rc*R[i,k]-sc*R[j,k]
        if v < -1.e-10: raise ValueError(v)
        sd=sqrt(max(0,v))
        cuts=sorted([t[k], t[i]+t[k], t[j]+t[k],t.sum(),1.])
        for left,right in zip(cuts,cuts[1:]):
            if right<=left:continue
            mid=(left+right)/2
            S=E[i]+E[k]*(mid<t[i]+t[k])
            T=E[j]+E[k]*(mid<t[j]+t[k])
            U=E[i]+E[j]+E[k]*(mid<t.sum())
            for A,C,sign in [(S,U,1),(U,T,1),(U,U,-1)]:
                a,b=z(t@A),z(t@C)
                h,g=A*sqrt(pi/2)*np.exp(a*a/2),C*sqrt(pi/2)*np.exp(b*b/2)
                lo,hi=z(right),z(left)
                for e in [1,-1]:
                    r0=r*e
                    mean=rc*a+sc*e*b
                    if sd<1e-6:
                        if min(abs(abs(mean)-lo),abs(abs(mean)-hi))<1e-8:raise ValueError('tie')
                        prob=float(lo<abs(mean)<hi)
                    else:
                        prob=ndtr((hi-mean)/sd)-ndtr((lo-mean)/sd)+ndtr((-lo-mean)/sd)-ndtr((-hi-mean)/sd)
                    val=sign*prob*np.exp(-.5*(a*a+b*b-2*r0*a*b)/d)/(pi*sqrt(d))
                    B[i,j]-=e*val
                    H+=val*(r0*(np.outer(h,h)+np.outer(g,g))-np.outer(h,g)-np.outer(g,h))
                    if details and val:
                        print(i,j,A,C,e,sign,val)
        B[j,i]=B[i,j]
    return H,B

@lru_cache(None)
def nodes(n):return roots_legendre(n)

def direct(R,t,order=22):
    """Integrate the acceptance region by classifying the first two coordinates."""
    bounds1=np.array([0,*sorted(z(v@t) for v in np.asarray([[1,0,0],[1,1,0],[1,0,1],[1,1,1]]))])
    bounds2=np.array([0,*sorted(z(v@t) for v in np.asarray([[0,1,0],[1,1,0],[0,1,1],[1,1,1]]))])
    X,W=nodes(order)
    r=R[0,1];d=1-r*r
    rc=(R[0,2]-r*R[1,2])/d;sc=(R[1,2]-r*R[0,2])/d
    sd=sqrt(1-rc*R[0,2]-sc*R[1,2])
    accept=0
    for l,h in zip(bounds1,bounds1[1:]):
        x=(l+h)/2+(h-l)*X[:,None]/2
        p1=2*ndtr(-(l+h)/2)
        for m,u in zip(bounds2,bounds2[1:]):
            p2=2*ndtr(-(m+u)/2)
            if p1<=t[0] or p2<=t[1] or max(p1,p2)<=t[0]+t[1]:continue
            ts=t[2]
            if p1<=t[0]+t[2]:ts=max(ts,t[0]+t[2])
            if p2<=t[1]+t[2]:ts=max(ts,t[1]+t[2])
            if max(p1,p2)<=t.sum():ts=t.sum()
            zz=z(ts)
            for sign in [1,-1]:
                y=sign*((m+u)/2+(u-m)*X[None,:]/2)
                mean=rc*x+sc*y
                p=ndtr((zz-mean)/sd)-ndtr((-zz-mean)/sd)
                density=np.exp(-.5*(x*x+y*y-2*r*x*y)/d)/(pi*sqrt(d))
                accept+=((W@(density*p))@W)*((h-l)*(u-m)/4)
    return 1-accept

def check():
    from polar_hessian import sample,evaluate
    rng=np.random.default_rng(13572)
    tol=[0.0]*4
    nrank2=0
    for trial in range(48):
        x,w,a=sample(3,rng)
        x=np.array([0,.71,1.94]) if trial==0 else x
        t=w*a
        R=np.cos(x[:,None]-x[None,:])
        if np.max(np.abs(R-np.eye(3)))<.9998:
            nrank2+=1
            H,B=faces(R,t)
            f,g,Q,_=evaluate(x,w,a,0)
            angle=(np.sin(x[None,:]-x[:,None])*B).sum(axis=1)
            tol[0]=max(tol[0],np.max(np.abs(Q[:3,:3]/a**2-H)))
            tol[1]=max(tol[1],np.max(np.abs(angle-g[3:])))
        R=R*.7+np.eye(3)*.3
        H,B=faces(R,t)
        C=rng.normal(size=(3,3))
        C=(C+C.T)/2;np.fill_diagonal(C,0)
        v=rng.normal(size=3)*t
        h=1e-3
        vals=[direct(R,t+x*h*v) for x in [-2,-1,0,1,2]]
        hh=(-vals[0]+16*vals[1]-30*vals[2]+16*vals[3]-vals[4])/(12*h*h)
        k=1e-5
        b=(direct(R+k*C,t)-direct(R-k*C,t))/(2*k)
        tol[2]=max(tol[2],abs(hh-v@H@v))
        tol[3]=max(tol[3],abs(b-.5*np.sum(B*C)))
    print('rank two',nrank2,'trials cross-check: weight Hessian, angle derivative', *tol[:2])
    print('rank three 48 trials vs quadrature: weight 2nd, correlation 1st',*tol[2:])
    if max(tol)>1e-6:raise ArithmeticError('check discrepancy',tol)
if __name__=='__main__':check()
