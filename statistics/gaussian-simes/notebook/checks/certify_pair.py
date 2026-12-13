"""Two fixed planar directions give a uniform improvement on note 16.
Ball arithmetic for the angular function, integer lower sums for every angle gap.
"""
from certify_angular import arb,pi,rt,G,radial,envelope,sqrt2pi,cert
import numpy as np

def check(condition,*args):
    if not condition:raise ArithmeticError(args)

def certificate(N=8192):
    scale=10**10
    check(N%2==0 and 4*N*scale<2**62)
    alpha=arb(1)/20
    A=alpha*99/1000
    a=rt*(1-alpha).erfinv()
    def entry(i):
        if i==N//2:return (0,0)
        c=(pi*i/N).cos()
        h=alpha*envelope(c,2,A,a)
        lower=int((h.lower()*scale).floor().unique_fmpz())
        upper=int((h.upper()*scale).ceil().unique_fmpz())
        check(0<=lower<=upper<=scale)
        return lower,upper
    table=[entry(i) for i in range(N//2+1)]
    tab=np.array(table+table[-2:0:-1],dtype=np.int64)
    # Every cell lies on a monotone segment of h. The shifted cell lies in
    # the union of two neighboring cells, including the periodic wraparound.
    lo=np.minimum(tab[:,0],np.roll(tab[:,0],-1))
    hi=np.maximum(tab[:,1],np.roll(tab[:,1],-1))
    lo2=np.tile(np.minimum(lo,np.roll(lo,-1)),2)
    hi2=np.tile(np.maximum(hi,np.roll(hi,-1)),2)
    bound=A+arb(int(hi.sum()))/(N*scale)
    check(bound<arb(54)/1000)
    print('grid',N,'scale',scale,'upper U',bound.str(17),flush=True)
    start=32
    best=N*scale
    for k in range(start,N//2):
        L=lo2[k:k+N]
        H=hi2[k:k+N]
        gap=np.maximum(0,np.maximum(lo-H,L-hi))
        v=int(np.minimum(np.minimum(lo,L),gap).sum())
        if v<best:best=v;winner=k
    pair=arb(best)/(N*scale)
    print('separation at least',start,'*pi/N. Minimum integral lower sum',best,
          'at index',winner,'pair bound',pair.str(17))
    # Near cluster. M is the minimum mass of a concentrated arc, p a trial
    # cut, theta the integration radius, delta the arc radius.
    M=arb(7)/10
    p=arb(66)/100
    theta=arb(7)/100
    delta=pi*start/N
    w=arb(1)/4
    def g(w,beta):
        z=rt*(1-alpha*w).erfinv()
        return (radial(2,z/beta.cos())[0]-A)/w
    h0=g(w,theta+delta)
    gp=g(p,arb(0))
    # The ratio in the single-direction optimization is increasing in z
    # all the way up to z_(alpha*p). Thus w>=p cannot do better than p.
    b=rt*(1-alpha*p).erfinv()
    S,f=radial(2,b)
    check(S>A and sqrt2pi*(-b*b/2).exp()*(S-A)>G(b)*f)
    check(h0>gp>0)
    close=(2*theta/pi)*((M-p)*h0).min(M*(h0-gp))
    far=(1-M)*pair/2
    print('h0',h0.str(13),'gp',gp.str(13),'close',close.str(13),'far',far.str(13))
    print('rank 2, alpha=1/20, upper bound including pair penalty',
          (bound-close.min(far)).str(16),flush=True)
    check(bound-close.min(far)<arb(5356)/100000)
    # Recompute note 16's fine-grid U(A) with the same rational data.
    check((alpha-arb(1)/20).contains(0) and (A-alpha*99/1000).contains(0))
    fine=cert(2,1,20,99,16384)
    check(fine<arb(5366723)/10**8)
    check(close>arb(14558)/10**8 and far>arb(13596)/10**8)
    final=fine-close.min(far)
    check(final<arb(5353127)/10**8)
    print('PASS, Gaussian rank at most 2, level 1/20, any m. Final upper endpoint',
          final.upper().str(16))
    print('The method gives a bound above the conjectured 0.05.')
if __name__=='__main__':
    certificate()
