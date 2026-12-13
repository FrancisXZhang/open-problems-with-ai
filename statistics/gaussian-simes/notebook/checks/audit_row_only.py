"""Finite checks for Notes 285-287, using integer grids and exact fractions."""
from fractions import Fraction as F
from itertools import product
from math import ceil


def changes():
    tested=changed=mixed=outside=0
    for weights in ((1,1,1,1),(1,3,1,2),(1,1,2,1,1)):
        n=len(weights)
        for size in range(2,min(n,4)):
            C=(1<<size)-1
            sets=[(s,2*sum(w for i,w in enumerate(weights) if s>>i&1))
                  for s in range(1,1<<n)]
            for x in product((1,2,4,7,11,17),repeat=n):
                z=(x[0],)*size+x[size:]
                def good(point):
                    return {s for s,t in sets if all(point[i]<=t for i in range(n) if s>>i&1)}
                before,after=good(x),good(z)
                loc0=any(not s&~C for s in before)
                loc1=any(not s&~C for s in after)
                assert loc1==(x[0]<=2*sum(weights[:size]))
                for J in range(size+1,n+2):
                    tested+=1
                    a={s for s in before if s.bit_count()<J}
                    b={s for s in after if s.bit_count()<J}
                    excess=int(bool(b))-int(bool(a))-int(loc1)+int(loc0)
                    if not excess:
                        continue
                    changed+=1
                    cross=side=False
                    for s,t in sets:
                        if s not in (a^b):
                            continue
                        assert s&C
                        assert any((x[i]<=t)!=(z[i]<=t) for i in range(size) if s>>i&1)
                        if s&~C:
                            assert all(x[i]<=2*J*max(weights)
                                       for i in range(size,n) if s>>i&1)
                            cross=True
                    if loc1!=loc0 and min(x[size:])<=2*J*max(weights):
                        side=True
                    assert cross or side
                    mixed+=int(cross)
                    outside+=int(side and not cross)
    print("small-set comparisons, differences, mixed witnesses, other witnesses",
          tested,changed,mixed,outside)


def intervals():
    cases=0
    for l,h,L,H in product(range(13),repeat=4):
        A=set(range(l+1,h+1))
        B=set(range(L+1,H+1))
        assert len(A^B)<=2*max(abs(l-L),abs(h-H))
        assert all(x<=max(h,H) for x in A^B)
        cases+=1
    print("radial intervals, including empty ones",cases)


def parameters():
    cases=0
    for L,H in product((1,F(3,2),4,10,100),(1,F(5,4),3,17,100)):
        U=L+2
        B=ceil(4*H)+2
        d2=F(1,10000*B*B*U)
        e2=d2/(10000*U)
        eta=d2/100
        zeta=e2/1000
        M=8*U+10
        assert 0<zeta<eta<F(1,2)
        assert B>4*H and B*B*d2< F(3,4)
        assert 2*zeta+eta+U*e2 < d2/16 < 1
        assert 2*zeta<e2/16 and M>U+d2/16
        assert M/2-F(3,2)*L>U+2*zeta
        assert 1-zeta-e2/64>d2/16
        for q2 in (d2,e2):
            assert 9*q2/64>=q2/8 and q2/8-e2/64>q2/16
        cases+=1
    print("parameter choices",cases)


def transfer():
    # Rational directions on the projective unit circle. For a pair,
    # sigma is the absolute determinant. Test all choices
    # of two directions and their respective representatives.
    def unit(x):
        return (1-x*x)/(1+x*x), 2*x/(1+x*x)
    vectors=[unit(F(i,5)) for i in range(-5,6)]
    sig=lambda a,b:abs(a[0]*b[1]-a[1]*b[0])
    s=[[sig(a,b) for b in vectors] for a in vectors]
    count=0
    for i,j,c,d in product(range(len(vectors)),repeat=4):
        q=s[i][j]
        assert q*(1-q*q)<=1-s[c][d]**2+2*(s[i][c]+s[j][d])
        count+=1
    print("pair replacements on the projective circle",count)


if __name__=="__main__":
    parameters()
    intervals()
    changes()
    transfer()
