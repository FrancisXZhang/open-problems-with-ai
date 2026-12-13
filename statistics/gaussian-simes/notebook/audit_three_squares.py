"""Floating cross-check of note 88. This is diagnostic, not an interval proof."""
import numpy as np
from math import sqrt,exp,pi
from scipy.special import ndtr,ndtri,roots_legendre,erfc
from scipy.stats import ncx2
from ridge_probe import direct

def threshold(t):return ndtri(.5*t)**2/2
def rho(R):
    return R[0,1],R[0,2],R[1,2]

def scalar(x,A,B,r,s,c):
    """d/du P(X_j>=A,X_k>=B | X_i=u), via original folded boundary."""
    p=sqrt(2*x)
    def edge(a,b,r,s):
        v=1-r*r
        beta=(c-r*s)/v
        tau=sqrt(1-s*s-beta**2*v)
        val=0.
        for sign in (-1,1):
            h=sign*sqrt(2*a)-r*p
            m=s*p+beta*h
            tail=ndtr((m-sqrt(2*b))/tau)+ndtr((-m-sqrt(2*b))/tau)
            val+=sign*exp(-h*h/(2*v))/sqrt(2*pi*v)*tail
        return r*val/p
    return edge(A,B,r,s)+edge(B,A,s,r)

def single(x,A,r):
    v=1-r*r
    return r/sqrt(4*pi*x*v)*sum(s*exp(-(s*sqrt(A)-r*sqrt(x))**2/v) for s in (1,-1))

angles,wt=roots_legendre(56)
def gamma(x,A,B,r,s,c):
    """f_x(A,B), integral over z>=B, via one polar angle and noncentral chi^2."""
    v=1-r*r
    b=(c-r*s)/v
    u=s-b*r
    d=1-s*s-v*b*b
    m=2*(u*u*x+b*b*A+2*u*b*sqrt(x*A)*angles)
    w=np.exp(-(A+r*r*x-2*r*sqrt(x*A)*angles)/v)*wt*sqrt(A/pi)/v**1.5
    return w@ncx2.pdf(2*B/d,3,m/d)*2/d,w@ncx2.sf(2*B/d,3,m/d)

def triple(x,A,B,r,s,c):
    f,q=gamma(x,A,B,r,s,c)
    g,u=gamma(x,B,A,s,r,c)
    assert abs(f-g)<2e-11
    return r*r*q+s*s*u-(r*r+s*s-2*r*s*c)*f

def one(R,t,n=56):
    r,s,c=rho(R)
    a=t.sum()
    A,B,C,H=map(threshold,(a,t[0]+t[1],t[0]+t[2],t[0]))
    d=m=0.
    err=0.
    nodes,weights=roots_legendre(n)
    cuts=sorted(set((A,B,C,H,H+3,H+14,H+45)))
    for low,high in zip(cuts,cuts[1:]):
        for h,w in zip(nodes,weights):
            x=(low+high+h*(high-low))/2
            q=erfc(sqrt(x))
            v0=min(1,q/t[0])
            v=v0-min(1,q/a)
            uj=v0-min(1,q/(t[0]+t[1]))
            uk=v0-min(1,q/(t[0]+t[2]))
            def integrand(deriv):
                return (v*deriv(x,A,A,r,s,c)
                        +uj*(single(x,B,r)-deriv(x,B,A,r,s,c))
                        +uk*(single(x,C,s)-deriv(x,A,C,r,s,c)))
            # compare two formulas on a subgrid, integrate the scalar formula
            value=integrand(scalar)
            if abs(h)<.11:err=max(err,abs(value-integrand(triple)))
            d+=w*(high-low)/2*value*t[0]
            m+=w*(high-low)/2*v*gamma(x,A,A,r,s,c)[0]*t[0]
    L=max(1.2,max(np.diag(np.linalg.inv(R))))
    def T(q):
        y=(q+t[0])/a
        u=(t[0]/a)**(L-1)
        return y**L*(y**(L-1)-u)/(1-u)
    b=r*r+s*s-2*c*r*s-((r-c*s)**2/(1-s*s))*(1-T(t[1]))-((s-c*r)**2/(1-r*r))*(1-T(t[2]))
    if d<m*b-1e-10 or err>1e-10:raise ArithmeticError((R,t,d,m*b,err))
    return d,m*b,err

if __name__=='__main__':
    for (r,s,c),w,alpha in [
        ((.25,.25,-.25),(1,1,1),.05),
        ((.25,-.25,.25),(400,2,1),.98),
        ((.25,0.,.25),(1,1,1000000),.001),
        ((.4,.35,.1),(3,8,29),.11),
        ((.75,.3,-.18),(1,5,2),.7),
        ((-.23,.09,.24),(16,1,3),.999)]:
        R=np.array([[1,r,s],[r,1,c],[s,c,1.]])
        t=np.array(w)*alpha/sum(w)
        out=np.array([one(np.roll(R,(i,i),axis=(0,1)),np.roll(t,i)) for i in range(3)])
        direct_gap=alpha-direct(R,t,64)
        diff=abs(direct_gap-sum(out[:,0]))
        if diff>2e-10:raise ArithmeticError((out,direct_gap,diff))
        print((r,s,c),w,alpha,'gap %.10g, difference %.3g, derivative error %.3g, bound %.10g'%(
              direct_gap,diff,max(out[:,2]),sum(out[:,1])),flush=True)
