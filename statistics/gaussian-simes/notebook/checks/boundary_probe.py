"""Floating exploration of incoming boundary contributions for 3 planar tests.
Split at every probability threshold. Not interval arithmetic.
"""
import numpy as np
from scipy.special import ndtri,ndtr,erfcx
from numpy.polynomial.legendre import leggauss
import sys
def z(q):return -ndtri(q/2)
def incoming(t,theta,npts=12):
    # theta relative to target 0, reduction mod pi in [0,pi]
    co=np.cos(theta)
    si=np.sin(theta)
    a=z(t.sum(axis=1))
    coef=t[:,1:]*co
    total=0
    nodes,weights=leggauss(npts)
    for m in (0,1):
        i,k=m,1-m
        b=z(t[:,0]+t[:,i+1])
        d=z(t[:,i+1]+t[:,k+1])
        c=z(t[:,i+1])
        for both,y in enumerate((b,a)):
            # roots for the other inside or outside and the source thresholds
            roots=[np.full_like(y,-10.),np.full_like(y,10.)]
            for j,x in [(i,y),(i,c),(i,d),(k,a),(k,d)]:
                for sign in (-1,1):
                    roots.append((sign*x-co[:,j]*y)/si[:,j])
            roots=np.sort(np.clip(np.stack(roots,axis=1),-10,10),axis=1)
            L,U=roots[:,:-1],roots[:,1:]
            mid=(L+U)/2
            zi=co[:,i,None]*y[:,None]+si[:,i,None]*mid
            zk=co[:,k,None]*y[:,None]+si[:,k,None]*mid
            ok=(U>L)&(abs(zi)>y[:,None])&((abs(zk)>a[:,None])==both)
            rows,cols=np.nonzero(ok)
            width=(U-L)[rows,cols]/2
            h=mid[rows,cols,None]+width[:,None]*nodes[None,:]
            xi=co[rows,i,None]*y[rows,None]+si[rows,i,None]*h
            u=t[rows,i+1]+(abs(zk[rows,cols])>d[rows])*t[rows,k+1]
            w=t[rows,0]+t[rows,i+1]+both*t[rows,k+1]
            pp=2*ndtr(-abs(xi))
            gain=np.sign(xi)*erfcx(abs(xi)/np.sqrt(2))*np.maximum(0,1/np.maximum(pp,u[:,None])-1/w[:,None])
            vals=(gain*np.exp(-(h*h+y[rows,None]**2)/2)*weights).sum(axis=1)*width/np.sqrt(2*np.pi)
            total=total+np.bincount(rows,coef[rows,i]*vals,minlength=len(t))
    return total

def scan(N):
    rg=np.random.default_rng(7352)
    for k in range(N):
        p=10000
        th=rg.uniform(.0001,np.pi-.0001,(p,2))
        if k%3==1:th[:,1]=np.clip(th[:,0]+rg.normal(size=p)*10**rg.uniform(-4,-.3,p),.0001,np.pi-.0001)
        level=rg.uniform(.002,.9999,p)
        beta=[1,.3,.1][k%3]
        w=rg.dirichlet([beta,beta,beta],p) if k%4 else np.ones((p,3))/3
        w=(w+1e-5)/(1+3e-5)
        t=w*level[:,None]
        r=incoming(t,th,16)
        i=np.argmin(r)
        if r[i]<-1e-8 or k%10==0:
            print(k,r[i],t[i],th[i],incoming(t[i:i+1],th[i:i+1],64),flush=True)
if __name__=="__main__":scan(int(sys.argv[1]) if len(sys.argv)>1 else 1)
