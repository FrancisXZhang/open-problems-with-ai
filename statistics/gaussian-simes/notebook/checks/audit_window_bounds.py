"""Check parameter choices, threshold products and Taylor powers by exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import floor


def parameters(L,gamma):
    e = min(F(1),2-gamma)/8
    b,h,c = 1-e,1-2*e,1-3*e
    eps = e/(8*(1+L))
    M = 8*L+10
    K = 1 + floor(2*(M+1)/e)
    D = 1 + floor((M+1+L*K)/e)
    J = 1 + floor(4*(M+1+L*K)/e)
    k0 = 2*J+D
    delta = min(eps/(4*k0),eps/(8*K),1/(10+10*L))
    assert 0<c<h<b<1 and b-h==h-c==1-b==e
    assert 1+c-gamma >= 5*e
    assert e-(e+L)*eps > e/2
    assert 1+c-gamma-(1+c+L)*eps > e/2
    assert 1-(1+L)*eps>b
    assert (k0-1)*delta <= eps/4 and K*delta<=eps/8
    assert delta*(2+4*(1+L)) < 1
    assert 2*K*delta <= eps/4
    assert e*K/2>M+1 and e*D>M+1+L*K and e*J/4>M+1+L*K
    assert 3*(1-(1+L)*eps) > F(29,10)
    assert M>4+4*L and M-6*L>2+2*L
    return e,eps,K,D,J,k0,delta


def derivative():
    # Enumerate nested first appearances, then the output of each derivative.
    n=5
    masses = [F(1,b) for b in (3,7,19,49,1057)]
    count=0
    for rank in product(range(n),repeat=n):
        if set(rank)!=set(range(max(rank)+1)):
            continue
        x=[sum(masses[j] for j in range(n) if rank[j]<=rank[i]) for i in range(n)]
        src=F(1)
        for a in x:
            src*=a
        def visit(i,p):
            if i==n:
                assert src<=p
                return 1
            return sum(visit(i+1,p*x[j]) for j in range(n) if rank[i]<=rank[j])
        count+=visit(0,F(1))
    print('mixed derivative assignments',count)


def taylor():
    # Four active thresholds. Outside weights below each level give
    # linear forms. Compare direct products to their exact expansion
    # on the Boolean cube, including repeated use of the same weight.
    for n in (3,5,7):
        w=[F(1,2**(j+4)) for j in range(n)]
        forms=[[v/F(1+i) if j%4<=i else 0 for j,v in enumerate(w)] for i in range(4)]
        assert all(sum(row)<=F(1,8) for row in forms)
        pol={(0,0): F(1)}
        for form in forms:
            nxt=pol.copy()
            for (deg,mask),coeff in pol.items():
                for i,z in enumerate(form):
                    key=(deg+1,mask | (1<<i))
                    nxt[key]=nxt.get(key,F(0))+coeff*z
            pol=nxt
        for (j,mask),val in pol.items():
            assert mask.bit_count()<=j
        for j in range(5):
            assert sum(v for (d,mask),v in pol.items() if d==j)<=F(1,8)**j*(1,4,6,4,1)[j]
        for s in range(1<<n):
            direct=F(1)
            for form in forms:
                direct*=1+sum(z for i,z in enumerate(form) if s>>i&1)
            assert direct==sum(v for (d,mask),v in pol.items() if s&mask==mask)
        print('Taylor variables and selections',n,1<<n)


if __name__=='__main__':
    for L,gamma in [(1,0),(F(3,2),F(3,2)),(2,F(19,10)),(10,F(199,100)),(4,0)]:
        print('L gamma',L,gamma,'e eps K D J k0 delta',*parameters(F(L),F(gamma)))
    count=0
    for i,j in product(range(10,101),range(100)):
        parameters(F(i,10),F(j,50))
        count+=1
    print('rational parameter samples',count)
    derivative()
    taylor()
