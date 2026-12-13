"""Vectorized three-coordinate second variation. Numerical exploration only."""
import numpy as np
from scipy.special import ndtr, ndtri
from math import pi
from itertools import combinations

def quad(R,t):
    n=len(t)
    H=np.zeros((n,3,3))
    B=np.zeros_like(H)
    E=np.eye(3)
    for i,j in combinations(range(3),2):
        k=3-i-j
        r=R[:,i,j];d=1-r*r
        rc=(R[:,i,k]-r*R[:,j,k])/d
        sc=(R[:,j,k]-r*R[:,i,k])/d
        sd=np.sqrt(np.maximum(1.e-24,1-rc*R[:,i,k]-sc*R[:,j,k]))
        cuts=np.sort(np.stack([t[:,k],t[:,i]+t[:,k],t[:,j]+t[:,k],t.sum(axis=1),np.ones(n)],axis=1),axis=1)
        for left,right in zip(cuts.T[:-1],cuts.T[1:]):
            lo=-ndtri(.5*right);hi=-ndtri(.5*left)
            mid=(right+left)/2
            S=E[i]+(mid<t[:,i]+t[:,k])[:,None]*E[k]
            T=E[j]+(mid<t[:,j]+t[:,k])[:,None]*E[k]
            U=E[i]+E[j]+(mid<t.sum(axis=1))[:,None]*E[k]
            for A,C,sign in [(S,U,1),(U,T,1),(U,U,-1)]:
                a,b=[-ndtri(.5*np.sum(t*q,axis=1)) for q in (A,C)]
                h,g=A*np.exp(.5*a*a)[:,None],C*np.exp(.5*b*b)[:,None]
                plus=minus=0
                for e in [1,-1]:
                    mean=np.abs(rc*a+sc*e*b)
                    prob=ndtr((hi-mean)/sd)-ndtr((lo-mean)/sd)+ndtr(-(lo+mean)/sd)-ndtr(-(hi+mean)/sd)
                    val=.5*sign*prob*np.exp(-.5*(a*a+b*b-2*r*e*a*b)/d)/np.sqrt(d)
                    plus=plus+val
                    minus=minus+e*val
                B[:,i,j]-=(2/pi)*minus
                H+=(r*minus)[:,None,None]*(h[:,:,None]*h[:,None,:]+g[:,:,None]*g[:,None,:])-plus[:,None,None]*(h[:,:,None]*g[:,None,:]+g[:,:,None]*h[:,None,:])
        B[:,j,i]=B[:,i,j]
    return H,B

def sample(n,rng,method):
    U=rng.normal(size=(n,3,3))
    U[:,:,2]*=np.exp(rng.uniform(-4,0,size=(n,1)))
    if method==0: U[:,:,2]*=0
    if method==1:
        ang=rng.uniform(0,pi,n)
        U[:,0]=np.array([1,0,0]);U[:,1]=np.stack([np.cos(ang),np.sin(ang),np.zeros(n)],axis=1)
        U[:,2]=np.stack([np.cos(ang),-np.sin(ang),rng.uniform(0,.3,n)],axis=1)
    U/=np.linalg.norm(U,axis=-1)[:,:,None]
    R=U@U.transpose(0,2,1)
    t=rng.dirichlet(np.full(3,.44),size=n)
    if method==1:t[:,1:]=t[:,1:].mean(axis=1,keepdims=True)
    a=rng.uniform(.002,.999,n) if method==2 else 1-np.exp(rng.uniform(-9,-.05,n))
    t=(t+1.e-6)/(1+3.e-6)*a[:,None]
    keep=(np.max(np.abs(R-np.eye(3)),axis=(1,2))<.99995)
    return R[keep],t[keep]

V=np.array([[1.,-1,0],[0.,1,-1]]).T
def report(R,t):
    H,B=quad(R,t)
    L=V.T@H@V
    ma=np.linalg.eigvalsh(L)[:,-1]
    mb=np.linalg.eigvalsh(H)[:,-1]
    k=np.argmin(ma)
    if ma[k]<-1.e-7:print('neg gap',ma[k],R[k].tolist(),t[k].tolist(),L[k],flush=True)
    k=np.argmin(mb)
    if mb[k]<-1.e-7:print('neg raw',mb[k],R[k].tolist(),t[k].tolist(),H[k],flush=True)
    return [len(t),int((ma<-1.e-7).sum()),int((mb<-1.e-7).sum()),int((np.max(abs(B),axis=(1,2))<1.e-5).sum())]
if __name__=='__main__':
    from ridge_probe import faces
    rng=np.random.default_rng(4577)
    R,t=sample(400,rng,2)
    H,B=quad(R,t)
    for i in range(len(t)):
        h,b=faces(R[i],t[i])
        if not np.allclose(h,H[i],atol=1.e-7) or not np.allclose(b,B[i],atol=1.e-7):
            raise ValueError('mismatch',i,h,H[i],b,B[i])
    for mode in (0,1,2,3):
        print('mode',mode,flush=True)
        c=np.zeros(4,int)
        for i in range(8):
            z=report(*sample(6000,rng,mode))
            c+=z
            if z[2]:break
        print(c,flush=True)
