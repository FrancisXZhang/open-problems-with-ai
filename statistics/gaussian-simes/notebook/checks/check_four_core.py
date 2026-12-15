"""Finite arithmetic for a triangle with three large absolute correlations.
Python 3.10+ and python-flint 0.9.0. See also check_four_maximum.py.
"""
from flint import arb as A, ctx
from check_four_surface import a,b,lam,points,levels

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec=120
one=A(1)
c=A(3)/4
lo=A(3)/5
hi=A(9)/10


def constants():
    gap=A(305)/1000
    assert 1-hi**2-(gap/(2*a))**2 > (A(42)/100)**2
    assert 2*gap/(A(42)/100)/(2*A.pi()).sqrt() < 1
    assert a**2*lo*(1+lo)>1
    val=sum(k*c/2*(A(k).log()+(k-2)*(A(7)/6).log())*
            (-l*l*lo/(1-lo)).exp() for k,l in enumerate(levels,2))
    assert val<A(12)/1000
    print("Bound on a negative strong edge with allocations < 0.012")


def positive(r,R,n):
    var=1-R*R
    g=A(0)
    for D,M,w,_ in points(n):
        if D is None:
            continue
        H=r*(b*b+M[0])/(1+r)-(R*D)**2/(2*var)
        B=b*b/2-(R*D+A(305)/1000-(1-R)*b).max(0)**2/(2*var)
        g+=w*H.min(B).exp()/(1+D/lam(b))
    return g/n


def gain(n):
    todo=[(lo,hi,0)]
    count=depth=0
    while todo:
        r,R,k=todo.pop()
        if positive(r,R,n)>A(101)/100:
            count+=1
            depth=max(depth,k)
        elif k==16:
            raise ArithmeticError((r,R,positive(r,R,n)))
        else:
            m=(r+R)/2
            todo.extend([(r,m,k+1),(m,R,k+1)])
    print("Integral grid",n,"leaves",count,"depth",depth,"lower bound 1.01")


def follower(w,W):
    rate=w/(1-w*w).sqrt()
    # The positive payment vanishes if w>=3/8.
    q=W/(1+W) if not w>=A(3)/8 else A(3)/11
    neg=c*(-a*a*w/(1-w)).exp()
    F=(A(3)/2)**q
    result=A(0)
    for length,x,y in [(F/9/(1-q),5,3),
                       (F*((A(7)/6).log()-one/9),3,2)]:
        pos3=(c-x*rate).max(0)*(q*b*b).exp()
        pos4=(c-y*rate).max(0)*(q*b*b).exp()
        result+=length*(3*(pos3+neg)/2+4*pos4.max(neg))
    return result


def costs(n):
    assert n%8==0
    for i in range(3*n//8):
        u,v=A(i)/n,A(i+1)/n
        assert follower(u,v)<A(84)/100
    assert follower(A(3)/8,one)<A(84)/100
    print("Follower intervals",3*n//8+1,"upper bound 0.84")


if __name__=="__main__":
    constants()
    gain(384)
    gain(513)
    costs(1024)
    costs(1504)
