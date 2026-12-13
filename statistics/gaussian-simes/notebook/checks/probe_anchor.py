"""Floating exploration only. Candidate cutoffs for note 171."""
import numpy as np
from scipy.special import ndtr, ndtri

def inspect(al,w):
    z=lambda p:-ndtri(p/2)
    a,b,c=map(z,(al, al*(1-w),al*w))
    L=np.sqrt(b*b-c*c)
    ratio=np.exp((a*a-c*c)/2)
    h=a*al/np.sqrt(2/np.pi)*np.exp(a*a/2)
    t=np.linspace(0,1,3000)
    V=w*h*(1+(t/a)**2)
    good=V<1
    angle=np.min(np.arctan(np.sqrt(t[good]**2-2*np.log1p(-V[good]))/a)-np.arctan(t[good]/a))
    smin=np.sin(angle)
    r=np.linspace(0.0001,np.cos(angle),10001)
    s=np.sqrt(1-r*r)
    vel=np.where(r < np.sqrt(0.5),2*r,1/s)
    lam=np.minimum(1,ratio/vel)
    hi=(a-r*c)/s
    lo=(-a-r*c)/s
    p=(ndtr(np.minimum(hi,L))-ndtr(np.maximum(lo,-L)))*lam
    q=ndtr((a-r*b)/s)-ndtr((-a-r*b)/s)
    exact=ndtr(np.minimum(a-r*b,0)/s)-ndtr((-a-r*b)/s)+np.maximum(a-r*b,0)/s/np.sqrt(2*np.pi)
    loss=0
    for v in np.linspace(0,1,101)[1:]:
        y=z(al*(1-w)*v)
        loss+=(ndtr((np.minimum(a,r*b)-r*y)/s)-ndtr((-a-r*y)/s))/100
    alt=loss+np.maximum(a-r*b,0)/s/np.sqrt(2*np.pi)
    e=np.where(r>smin,alt-q,0)
    margin=p-q-e
    j=margin.argmin()
    print([round(margin[(r>=c0)&(r<c1)].min(),6) for c0,c1 in [(0,.21),(.21,.42),(.42,.6),(.6,.69),(.69,.82),(.82,1)]])
    z=margin[r>=smin].min()
    print('%5g %6g %8.3f deg minSigma=%5.3f Rmin=%5.3f margin=%+9.4g tail=%+9.4g'%(al,w,np.rad2deg(angle),smin,r[j],margin[j],z))

if __name__=="__main__":
    for w in (.9,.925,.94,.95,.96,.965,.97,.975,.98,.985,.99,.995,.999):
        inspect(.05,w)
