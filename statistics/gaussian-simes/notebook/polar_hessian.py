"""Floating exploration for angular and weight derivatives. Angles in radians, sum weights=1.
An interval between ordering changes is split using the envelope of affine functions
of tan(theta-center). All numerical results are exploratory only.
"""
import numpy as np
from scipy.special import ndtri,ndtr
from math import pi
from functools import lru_cache

def pieces(x,w,a):
    n=len(x)
    z=lambda u:-ndtri(.5*a*u)
    i,j=np.triu_indices(n,1)
    p=(x[i]+x[j])/2
    edges=np.unique(np.r_[0,pi,(p%pi),((p+pi/2)%pi),((x+pi/2)%pi),pi/2])
    mid=(edges[1:]+edges[:-1])/2
    u=(mid[:,None]-x+pi/2)%pi-pi/2
    idx=np.argsort(abs(u),axis=1)
    shifts=mid[:,None]-np.take_along_axis(u,idx,axis=1)
    fractions=np.cumsum(w[idx],axis=1)
    fractions[:,-1]=1
    zvals=z(fractions)
    segments=[]
    for r,(l,h) in enumerate(zip(edges,edges[1:])):
        if h-l<2e-14:continue
        m=mid[r]
        U=m-shifts[r]
        c=np.cos(U)/zvals[r]
        d=np.sin(U)/zvals[r]
        # cos(t+U)/z = cos(t) (c - tan(t) d).
        v=np.abs(d[i]-d[j])>1e-15
        t=m+np.arctan((c[i[v]]-c[j[v]])/(d[i[v]]-d[j[v]]))
        pts=np.unique(np.r_[l,np.sort(t[(t>l)&(t<h)]),h])
        win=np.argmax(c-np.tan((pts[:-1,None]+pts[1:,None])/2-m)*d,axis=1)
        for b,e,k in zip(pts,pts[1:],win):
            if e-b<2e-13:continue
            sub=tuple(sorted(idx[r,:k+1]))
            site=idx[r,k]
            if len(segments) and segments[-1][2]==sub and segments[-1][3]==site:
                segments[-1][1]=e
            else:segments.append([b,e,sub,site,shifts[r,k],zvals[r,k]])
    return segments

@lru_cache(None)
def nodes(n):
    return np.polynomial.legendre.leggauss(n)
def evaluate(x,w,a,order=24):
    seg=pieces(x,w,a)
    n=len(x)
    grad=np.zeros(2*n)
    Q=np.zeros((2*n,2*n))
    f=0
    if order:u0,w0=nodes(order)
    switches=[]
    for t,(l,h,S,i,center,z) in enumerate(seg):
        L=l-center
        H=h-center
        if order:
            angles=(L+H)/2+u0*(H-L)/2
            f+=.5*(H-L)*np.dot(np.exp(-.5*(z/np.cos(angles))**2),w0)
        grad[list(S)]+=a*pi*(ndtr(z*np.tan(H))-ndtr(z*np.tan(L)))
        grad[n+i]+=np.exp(-.5*(z/np.cos(L))**2)-np.exp(-.5*(z/np.cos(H))**2)
        l2,h2,T,j,newc,b=seg[(t+1)%len(seg)]
        if i==j and S==T:continue
        x0=H
        x1=l2-newc
        D=x0-x1
        R=z/np.cos(x0)
        if abs(R*np.cos(x1)-b)>1e-7 or abs(np.sin(D))<1e-11:raise ValueError(seg)
        G=np.exp(-.5*R*R)
        p=R*np.sin(x0)
        q=R*np.sin(x1)
        r=np.zeros(2*n);s=np.zeros(2*n);v=np.zeros(2*n)
        r[list(S)]=a*np.sqrt(pi/2)*np.exp(.5*z*z)
        s[list(T)]=a*np.sqrt(pi/2)*np.exp(.5*b*b)
        v[n+i]=1;v[n+j]-=1
        Q+=G/np.sin(D)*(np.cos(D)*(np.outer(r,r)+np.outer(s,s))-np.outer(r,s)-np.outer(s,r)+np.outer(v,q*r-p*s)+np.outer(q*r-p*s,v)+p*q*np.outer(v,v))
        switches.append((S,T,i,j,D,G,R))
    return f/pi,grad/pi,Q/pi,switches

def sample(n,rng):
    x=np.sort(rng.random(n))*pi
    w=rng.dirichlet(np.ones(n)*rng.uniform(.6,5))
    alpha=rng.uniform(.005,.995)
    return x,w,alpha
def gap_hessian(Q):
    n=len(Q)//2
    D=np.eye(n)-np.roll(np.eye(n),1,axis=1)
    return np.diag(D@Q[:n,:n]@D.T)

if __name__=='__main__':
    rng=np.random.default_rng(917)
    for n in [3,4,6]:
        x,w,a=sample(n,rng)
        y=np.r_[w,x]
        H=lambda y:evaluate(y[n:],y[:n],a,64)
        v=rng.normal(size=2*n);v[:n]-=v[:n].mean()
        h=1e-6
        f,g,Q,s=H(y)
        A=H(y+h*v);B=H(y-h*v)
        print(n,'prob',f,'gradient',g@v,(A[0]-B[0])/2/h,'hessian',v@Q@v,(A[1]-B[1])@v/2/h,'maxerr',np.max(abs(Q@v-(A[1]-B[1])/2/h)),flush=True)
