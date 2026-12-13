"""Explore one-sided mass derivative into a correlated direction at an orthogonal pair.
Floating point only. H_i conditions on a singleton touch and no earlier success.
"""
import numpy as np
from scipy.special import ndtr,ndtri

def entry(x,n=24):
    t1,t2,rho,angle=x
    r1,r2=rho*np.cos(angle),rho*np.sin(angle)
    s=np.sqrt((1-rho)*(1+rho))
    a=t1+t2
    def iquad(r,u,z,p,q):
        y,w=np.polynomial.legendre.leggauss(n)
        h=-ndtri((p+.5*(q-p)*(1+y))*.5)
        score=0.
        for sign in (1,-1):
            mu=r*z+sign*u*h
            if s==0:
                score=score+.5*(np.abs(mu)>=z)
            else:
                score=score+.5*(ndtr((mu-z)/s)+ndtr((-mu-z)/s))
        return w@score/2
    z1,z2,z=-ndtri(np.array([t1,t2,a])*.5)
    H1=iquad(r1,r2,z1,a,1)
    H2=iquad(r2,r1,z2,a,1)
    F1=iquad(r1,r2,z,t2,a)
    F2=iquad(r2,r1,z,t1,a)
    return np.asarray([H1,H2,F1,F2,H1+H2,H1+H2-(t1*(1-F1)+t2*(1-F2))/(1-a)])

def batch(x1,x2,rho,angle,n=12):
    r1,r2=rho*np.cos(angle),rho*np.sin(angle)
    s=np.sqrt((1-rho)*(1+rho))
    a=x1+x2
    y,w=np.polynomial.legendre.leggauss(n)
    z1,z2,z=-ndtri(np.array([x1,x2,a])*.5)
    def iquad(r,u,z,p,q):
        score=0.
        for y0,w0 in zip(y,w):
            h=-ndtri((p+.5*(q-p)*(1+y0))*.5)
            for sign in (1,-1):
                mu=r*z+sign*u*h
                score=score+.25*w0*(ndtr((mu-z)/s)+ndtr((-mu-z)/s))
        return score
    H=iquad(r1,r2,z1,a,1)+iquad(r2,r1,z2,a,1)
    slack=(x1*(1-iquad(r1,r2,z,x2,a))+x2*(1-iquad(r2,r1,z,x1,a)))/(1-a)
    return H,H-slack

if __name__=="__main__":
    rng=np.random.default_rng(1204)
    for trial in range(3):
        m=40000
        r=rng.uniform(.001,1,m)
        theta=rng.uniform(.001,1.57,m)
        if trial==0:
            X=rng.dirichlet(np.array([.5,.5,.9]),m).T
        else:
            X=rng.dirichlet(np.array([2,.55,.6]),m).T
            if trial==2:
                r=1-rng.random(m)**4*.6
                theta=1.570796-rng.random(m)**4
        t1,t2=np.maximum(X[0],X[1]),np.minimum(X[0],X[1])
        ok=(t2>1e-7)&(X[2]>.001)&(r<1-1e-10)
        args=np.array([t1[ok],t2[ok],r[ok],theta[ok]])
        H,A=batch(*args)
        print('tested',len(H),'exceed 1 in H, A',sum(H>1.0001),sum(A>1.0001))
        for v in (H,A):
            idx=np.argmax(v)
            print('best',v[idx],args[:,idx],entry(args[:,idx],96),flush=True)
