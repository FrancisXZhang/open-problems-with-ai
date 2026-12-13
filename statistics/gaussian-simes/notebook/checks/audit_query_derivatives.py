"""Exact tests of Notes 279-280. Only the Python standard library is used."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

# Each exterior coordinate has CDF u**d. Integrating an interior probe
# with a power-law marginal yields q**k (and a constant for a point mass).
# Units in this test absorb the fixed B denominators.
@lru_cache(maxsize=3000)
def grid(t, d, base, lam):
    # Integrate by the full arrangement of ALL subset cuts, with no
    # assumption about which subsets are nested or actually selected.
    m = len(t)
    sums = [sum((t[j] for j in range(m) if s >> j & 1), F(0))
            for s in range(1 << m)]
    cuts = sorted({a+lam*w for w in sums for a in base} | {F(0), F(1)})
    assert cuts[0] == 0 and cuts[-1] == 1
    mids = [(x+y)/2 for x,y in zip(cuts,cuts[1:])]
    probs = [[y**p-x**p for x,y in zip(cuts,cuts[1:])] for p in d]
    ok = {(a, s): sum(1 << j for j,v in enumerate(mids) if v <= a+lam*w)
          for a in base for s,w in enumerate(sums)}
    groups = {}
    for b in product(range(len(mids)), repeat=m):
        choices = tuple(max(w for s,w in enumerate(sums)
                            if all(ok[a,s] >> b[j] & 1
                                   for j in range(m) if s >> j & 1))
                        for a in base)
        groups[choices] = groups.get(choices,F(0)) + prod(probs[j][v] for j,v in enumerate(b))
    assert sum(groups.values()) == 1
    return tuple((p,M,tuple(a+lam*w for a,w in zip(base,M))) for M,p in groups.items())


def moment(t,d,b,lam,k,h,shift):
    return sum(p*prod(x**r*(w+z)**u for x,w,z,r,u in zip(q,M,shift,k,h))
               for p,M,q in grid(t,d,b,lam))


def omit(seq,j):
    return seq[:j]+seq[j+1:]


def derivative(t,d,b,lam,k,h,shift,c,v,ibp=False):
    # Interior derivative and all jump terms in 279 (2).
    interior = F(0)
    for p,M,q in grid(t,d,b,lam):
        term = p*prod(x**r*(w+z)**u for x,w,z,r,u in zip(q,M,shift,k,h))
        interior += term*sum((a+v*w)*r/x for a,w,r,x in zip(c,M,k,q))
    jumps = F(0)
    for j,w in enumerate(t):
        if ibp and j != 0:
            continue
        for i in range(len(b)):
            # Place the two copies of the i-th query next to each other.
            bb = b[:i+1]+tuple(a+lam*w for a in b[i:])
            for p,M,q in grid(omit(t,j),omit(d,j),bb,lam):
                def part(l, plus):
                    z = l+int(plus)
                    return q[z]**k[l]*(M[z]+shift[l]+w*plus)**h[l]
                delta = (part(i,True)-part(i,False))*prod(
                    part(l,l>i) for l in range(len(b)) if l != i)
                x = q[i+1]
                speed = c[i]+v*(w+M[i+1])
                # For the external derivative in (1), use test weight
                # u**(d_j-1)*(1-u) with zero endpoints, not the CDF density.
                factor = -x**(d[j]-1)*(1-x) if ibp else speed*d[j]*x**(d[j]-1)
                jumps += p*factor*delta
    return jumps if ibp else interior+jumps


def differences(vals):
    while vals:
        yield vals[0]
        vals = [b-a for a,b in zip(vals,vals[1:])]


def newton(values):
    # Convert samples at i/n into exact coefficients in x.
    n = len(values)-1
    out = [F(0)]*(n+1)
    basis = [F(1)]
    for i,delta in enumerate(differences(values)):
        for j,b in enumerate(basis):
            out[j] += delta*b
        basis = [(-i*a+n*b)/(i+1) for a,b in zip(basis+[F(0)],[F(0)]+basis)]
    return out


def rules():
    counts = [0,0,0]
    for m in (1,2,3):
        t = (F(1,19),F(1,17),F(1,23))[:m]
        d = (2,1,2)[:m]
        for b,k in (((F(1,5),F(1,5)),(1,2)), ((F(1,7),F(2,9)),(2,1)),
                    ((F(1,9),F(2,15),F(1,3)),(1,1,2))):
            if m==3 and len(b)>2:
                continue
            zero = (F(0),)*len(b)
            for lam,c,v in ((F(0),zero,F(1)), (F(2,5),tuple(F(i+1,81) for i in range(len(b))),F(1,4))):
                n = sum(k)+sum(d)
                for h in (zero, tuple((i+1)%3 for i in range(len(b)))):
                    h = tuple(map(int,h))
                    z = tuple(F(i,75) for i in range(len(b)))
                    values = [moment(t,d,tuple(a+y*F(i,n) for a,y in zip(b,c)),
                                     lam+v*F(i,n),k,h,z) for i in range(n+1)]
                    coef = newton(values)
                    assert coef[1] == derivative(t,d,b,lam,k,h,z,c,v)
                    probe = F(1,29)
                    assert sum(a*probe**j for j,a in enumerate(coef)) == moment(
                        t,d,tuple(a+y*probe for a,y in zip(b,c)),lam+v*probe,k,h,z)
                    counts[0]+=1
                    # Check that the exterior derivative is the negative
                    # derivative of its test weight, integrated over full cells.
                    assert derivative(t,d,b,lam,k,h,z,c,v,True) == (
                        moment(t,d,b,lam,k,h,z) -
                        moment(t,(d[0]-1,)+d[1:],b,lam,k,h,z))
                    counts[1]+=1
        if m==3:
            continue
        # Inserting a new point mass leaves a moving lower copy. Integrate
        # both pieces of (3), including the derivative of the mass power.
        for lam in (F(0),F(1,3),F(1)):
            for i in (0,1):
                b=(F(1,6),F(1,5),F(1,3))
                w=F(1,31)
                k=(2,1,2); h=(1,2,1); u=tuple(int(j==i) for j in range(3))
                n = sum(k)+sum(d)+sum(h)+1
                vals=[]; ends=[]
                for a in range(n+1):
                    z=tuple(w*(F(a,n) if j==i else int(j>i)) for j in range(3))
                    bb=tuple(x+lam*y for x,y in zip(b,z))
                    hh=tuple(x-y for x,y in zip(h,u))
                    vals.append(w*(lam*derivative(t,d,bb,lam,k,h,z,u,0)
                                   +h[i]*moment(t,d,bb,lam,k,hh,z)))
                    if a in (0,n):
                        ends.append(moment(t,d,bb,lam,k,h,z))
                assert sum(c/(j+1) for j,c in enumerate(newton(vals))) == ends[1]-ends[0]
                counts[2]+=1
    print("velocity, exterior integration by parts, integrated insertion",*counts)


def degrees():
    # Taylor coefficients from full cells on every available subset.
    # No derivative recurrence is used here.
    n=3
    tests=0
    for t in ((F(1,19),F(1,11),F(1,9)), (F(1,13),)*3):
        d=(1,2,1)
        b=(F(1,6),F(1,5))
        k=(1,2)
        order=sum(d)+sum(k)
        for h in ((0,0),(1,0)):
            poly={}
            for mask in range(1<<n):
                take=lambda seq:tuple(x for j,x in enumerate(seq) if mask>>j&1)
                poly[mask]=newton([moment(take(t),take(d),b,F(i,order),k,h,(0,0))
                                    for i in range(order+1)])
            for mask in range(1<<n):
                for r in range(mask.bit_count()-sum(h)):
                    assert sum((-1)**((mask^s).bit_count())*poly[s][r]
                               for s in poly if s&mask==s)==0
                    tests+=1
    print("vanishing Boolean coefficients",tests)


if __name__=="__main__":
    rules()
    degrees()
