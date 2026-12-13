"""Polar integration of the two-endpoint difference on an arc and its complement."""
import numpy as np
from math import pi
from scipy.special import ndtri
def arc(x,t,n):
    # x sorted in increasing order on the circle, unfolded
    k=len(x)
    left=x[-1]-pi/2; right=x[0]+pi/2
    theta=left+(right-left)*(np.arange(n)+.5)/n
    c=np.cos(theta[:,None]-x)**2
    z=ndtri(np.arange(1,k+1)*t/2)**2
    def F(c):
        if c.shape[1]==0:return 0
        v=-np.sort(-c,axis=1)
        return np.exp(-.5*np.min(z[:c.shape[1]]/np.maximum(v,1e-250),axis=1))
    return np.mean(F(c)-F(c[:,1:])-F(c[:,:-1])+F(c[:,1:-1]))*(right-left)/pi
def pair(x,i,j,alpha,n):
    assert i<j
    return arc(x[i:j+1],alpha/len(x),n)+arc(np.r_[x[j:],x[:i+1]+pi],alpha/len(x),n)
def totals(x,a,n):
    return np.array([pair(x,i,j,a,n) for i in range(len(x)) for j in range(i+1,len(x))])
if __name__=='__main__':
    rng=np.random.default_rng(246)
    for m in range(3,8):
        for a in [.05,.5,.9]:
            best=-100
            for _ in range(180):
                x=np.sort(rng.random(m)*pi)
                j=rng.integers(1,m)
                v=pair(x,0,j,a,720)
                if v>best:
                    v=pair(x,0,j,a,16000)
                    if v>best:
                        best=v; z=x/pi,j
            print(m,a,best,z,flush=True)
