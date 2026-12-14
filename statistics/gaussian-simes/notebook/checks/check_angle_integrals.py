"""Compare Note 549 with differences of direct, piecewise Gaussian integrals.
All labelled data and step sizes below define exact real inputs. The finite
difference comparisons are diagnostics, not a Taylor remainder certificate.
"""
from itertools import combinations, permutations

from flint import arb, acb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 256
pi = arb.pi()
root = arb(2).sqrt()
norm = (2*pi).sqrt()
seen = set()


def G(x):
    return (x/root).erfc()


def z(t):
    return root*(1-t).erfinv()


def phi(x):
    return (-x*x/2).exp()/norm


def cot(x):
    return x.cos()/x.sin()


def lt(x, y):
    assert x < y or x > y, (x,y)
    return x < y


def piece(a, b, u, v, A, B):
    # Direct arrangement of all affine functions in (2) of Note 548.
    # No dependence on the d, x0, r formulas or on the curvature table.
    # Within each of P,U and Q,V the lines are parallel.
    terms = [(arb(0), -cot(A/2)), (arb(0), cot(B/2)),
             (b/A.sin(), -cot(A)), (b/B.sin(), cot(B)),
             (u/A.sin(), -cot(A)), (v/B.sin(), cot(B))]
    def y(k, x):
        p,q = terms[k]
        return p+q*x
    cuts = [-a, a]
    for i,j in combinations(range(6),2):
        if (i,j) in ((2,4),(3,5)):
            continue
        t = (terms[j][0]-terms[i][0])/(terms[i][1]-terms[j][1])
        if lt(-a,t) and lt(t,a):
            cuts.append(t)
    cuts.sort()
    pieces = []
    for l,r in zip(cuts,cuts[1:]):
        assert l < r
        mid = (l+r)/2
        vals = [y(k,mid) for k in range(6)]
        assert all(abs(vals[i]-vals[j])>0 for i,j in combinations(range(6),2))
        def low(*indices):
            return min(indices,key=vals.__getitem__)
        def high(*indices):
            return max(indices,key=vals.__getitem__)
        E = high(0,1)
        T = high(E,low(4,5,high(2,3)))
        if pieces and pieces[-1][2:]==(E,T):
            pieces[-1]=(pieces[-1][0],r,E,T)
        else:
            pieces.append((l,r,E,T))
    total = arb(0)
    for l,r,E,T in pieces:
        if E==T:
            continue
        def integrand(x, analytic):
            return phi(x)*(G(y(E,x))-G(y(T,x)))
        val = acb.integral(integrand,l,r)
        assert val.imag.contains(0) and val.real.rad()<arb("1e-58")
        assert val.real>0
        total += val.real
    return total


def acceptance(a,t,gaps):
    total = arb(0)
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        total += piece(a,z(t[j]+t[k]),z(t[j]),z(t[k]),gaps[i],gaps[k])
    return total


def side(a,b,u,A,B,C):
    sA,sB,sC = A.sin(), B.sin(), C.sin()
    cA,cB,cC = A.cos(), B.cos(), C.cos()
    x0 = (sB-sA)*b/sC
    d = (sB*u-sA*b)/sC
    r = (B/2).sin()*u/(A+B/2).sin()
    h = (C/2).tan()
    Lb,Lu = 1/(2*phi(b)),1/(2*phi(u))
    def fA(x):
        return phi((x-cA*u)/sA)
    def fB(x):
        return phi((x+cB*b)/sB)
    middle = arb(0)
    top = arb(0)
    if lt(a,x0):
        seen.add("absent")
        return middle,top
    if lt(-a,x0):
        seen.add("centre")
        middle += h*Lb*phi(h*b)
    elif lt(-a,d):
        seen.add("left")
        middle += cot(B)*Lb*fB(-a)
    if lt(a,d):
        seen.add("pair")
        middle -= cot(B)*Lb*fB(a)
        assert r>a
    else:
        if lt(-a,d):
            seen.add("switch")
            R = Lu/Lb
            middle += Lb*fB(d)*(cC*(1+R*R)-R)/sC
        else:
            seen.add("single")
            assert r>a
            middle -= cot(A)*Lu*fA(-a)
        if lt(a,r):
            seen.add("right")
            middle += cot(A)*Lu*fA(a)
        else:
            seen.add("cancel")
            assert d<r
            q = cot(A+B/2)
            top += q*Lu*phi(u*q)
    return middle,top


def trace(a,t,gaps):
    total = arb(0)
    cancel = arb(0)
    for i,j,k in permutations(range(3)):
        # For oriented (i,j,k), the gap between i and j is opposite k.
        A,B,C = [gaps[(p+1)%3] for p in (k,j,i)]
        value,other = side(a,z(t[j]+t[k]),z(t[j]),A,B,C)
        total += value
        cancel += other
    assert abs(cancel)<arb("1e-55")
    return 2*total


def sample(a,t,degrees,label,negative=False):
    assert sum(degrees)==180 and min(degrees)>=54 and max(degrees)<=66
    gaps = [pi*d/180 for d in degrees]
    al = G(a)
    assert abs(sum(t)-al)<arb("1e-65") and min(t)>0
    v = trace(a,t,gaps)
    q = acceptance(a,t,gaps)
    margin = q-(1-al)
    assert margin>0
    if a>arb("0.065"):
        assert v>arb("0.00192")
        assert margin>arb("0.00095")*t[0]*t[1]*t[2]/al
    else:
        assert margin>arb("0.001")*(1-al)*(al-max(t))
    step = min(t)*arb("1e-12")
    diff = arb(0)
    for i,j in combinations(range(3),2):
        for h in (step,-step):
            r = t.copy()
            r[i] += h
            r[j] -= h
            diff += q-acceptance(a,r,gaps)
    diff /= step**2
    assert abs(diff-v)<arb("1e-16")
    if negative:
        assert diff<0 and v<0
        assert arb("1.979") < margin*10**16 < arb("1.980")
        print("Negative trace case: 1.979 < 10^16 (alpha-F) < 1.980")
    print(label, "gaps", degrees)
    for tag,x in (("trace",v),("alpha-F",margin)):
        n = int((x*10**12).floor().unique_fmpz())
        assert n < x*10**12 < n+1
        print(f"{n} < 10^12 ({tag}) < {n+1}")


if __name__=="__main__":
    for num,den,w,ang in [
            (1,20,[2,3,5],[54,60,66]),
            (1,2,[1,9,70],[56,65,59]),
            (9,10,[8,17,42],[62,54,64]),
            (94,100,[1,3,40],[55,59,66]),
            (98,100,[2,5,19],[55,66,59]),
            (99,100,[55,1,2],[54,65,61]),
            (999,1000,[3,4,101],[54,65,61])]:
        al = arb(num)/den
        sample(z(al),[al*n/sum(w) for n in w],ang,f"alpha={num}/{den}, weights={w}")
    a = arb("1e-8")
    sample(a,[G(a)-2*a,a,a],[56,66,58],"a=1e-8, t2=t3=a",True)
    assert len(seen)==8, sorted(seen)
    print("All endpoint types exercised. Three-direction central difference errors < 1e-16.")
