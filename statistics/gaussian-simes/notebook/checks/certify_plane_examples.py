"""Independent rejection intervals by midpoint and trapezoid on a half circle.
Uses note 172. Angle data are rational degrees. Requires python-flint.
"""
from flint import arb as A, ctx
from fractions import Fraction as F
from math import lcm
import sys

fine='--fine' in sys.argv
extra='--extra' in sys.argv
ctx.prec=320 if extra else 240 if fine else 160
def check(tag, ok):
    if not ok:
        raise ArithmeticError(tag)

def bounds(beta,weights,N,alpha=F(1,20)):
    """Positive integer weights and rational degree angles."""
    beta=[F(b)%180 for b in beta]
    check('input',len(beta)==len(weights)>0 and all(isinstance(w,int) and w>0 for w in weights))
    D=4*lcm(N,*[b.denominator for b in beta])
    half=180*D
    pts=[(int(b*D),w) for b,w in zip(beta,weights)]
    total=sum(weights)
    cache={}
    pi=A.pi()
    p=A(alpha.numerator)/alpha.denominator
    def inv(q):
        if q not in cache:
            t=2*(p*q/total).erfcinv()**2
            check('curvature',t>=3)
            cache[q]=1/t
        return cache[q]
    invmax=inv(total)
    # The squared absolute projection equals (1+cos(2 theta-2 beta))/2.
    trig=[(2*pi*b/half).sin_cos() for b,w in pts]
    # Fix the projection ranking inside every cell. At crossing angles
    # an active set can have a downward cusp. All breaks are rational.
    cuts=set(range(0,half+1,half//N))
    for i,(b,_) in enumerate(pts):
        for b2,_ in pts[:i]:
            if b!=b2:
                root=(b+b2)//2
                cuts.add(root)
                cuts.add((root+half//2)%half)
    cuts=sorted(cuts)
    check("breakpoints",all(a%2==0 for a in cuts))
    def one(th):
        sn,cs=(pi*2*th/half).sin_cos()
        dist=[abs(th-b) for b,w in pts]
        order=sorted(range(len(pts)),key=lambda i:min(dist[i],half-dist[i]))
        top=A(0)
        q=0
        for i in order:
            q+=pts[i][1]
            s,c=trig[i]
            score=(1+s*sn+c*cs)/2
            if score*invmax < top: # later terms have no larger projection
                break
            top=top.max(score*inv(q))
        if top>0:
            return (-1/(2*top)).exp()
        check('end',top.upper()<A('1e-20'))
        return A('0 +/- 1e-30')
    lo=hi=A(0)
    left=one(0)
    for x,y in zip(cuts,cuts[1:]):
        right=one(y)
        mid=one((x+y)//2)
        w=A(y-x)/half
        h2=(pi*w)**2
        lo+=w*(mid-h2/24)
        hi+=w*((left+right)/2+h2/12)
        left=right
    check('ordering',lo<hi)
    return lo,hi,len(cuts)-1

def example(name,beta,w,N):
    if extra:
        N *= 16
    elif fine:
        N *= 4
    lo,hi,ncells=bounds(beta,w,N)
    scale=10**10
    left=int((lo*scale).floor().unique_fmpz())
    right=int((hi*scale).ceil().unique_fmpz())
    check("verified decimal cover",A(left)/scale<=lo and A(right)/scale>=hi)
    check(name,hi<A(1)/20)
    print(name,len(beta),N,ncells,'[0.%010d, 0.%010d]'%(left,right),flush=True)

if __name__=='__main__':
    print("bits",ctx.prec,"alpha 1/20","name directions grid pieces interval",flush=True)
    arcs=[F(-25,2)+F(25*i,89) for i in range(90)]
    example('hundred',arcs+[16,28,38,51,62,80,89,100,120,155],[1]*100,2048)
    example("closer",[0,F(8999,100),F(9001,100)],[90,5,5],16384)
    example('near-perpendicular',[0,89,91],[90,5,5],8192)
    example('split',[0,78,102,44,59,135],[360,5,5,10,15,5],4096)
    example('tilt',[0,65,66,102,103,115,120],[90,2,2,1,2,1,2],4096)
    example('cluster-edge',[F(-25,2),F(25,2),65,115],[45,45,5,5],4096)
