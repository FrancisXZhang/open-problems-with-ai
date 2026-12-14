"""Arb certificate for the three-line example and mixed curvature formula.
All input data except the proposed boundary labels are rational or pi times rational.
Each segment is checked along its whole length in Cartesian coordinates.
"""
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 192
pi = arb.pi()
a = arb(991) / 1000
w = [arb(x)/1000 for x in (991, 1, 8)]
x = [pi*x/1000 for x in (0, 266, 790)]
u = [(t.cos(), t.sin()) for t in x]
sets = {mask: [i for i in range(3) if mask & 1 << i] for mask in range(1, 8)}
z = {m: arb(2).sqrt() * (1-a*sum(w[i] for i in idx)).erfinv() for m, idx in sets.items()}
lambdas = {m: (pi/2).sqrt() * (v*v/2).exp() for m, v in z.items()}
# (subset bit mask, zero-based pivot, number of half turns added to pivot)
labels = [(5,2,-1), (7,1,0), (7,2,-1), (3,1,0), (3,0,0), (7,2,0),
          (7,0,0), (6,2,0), (7,0,1), (7,1,0), (5,0,1), (5,2,0)]
assert labels[-1] == (labels[0][0], labels[0][1], labels[0][2]+1)


def dot(y, v):
    return y[0]*v[0] + y[1]*v[1]


def det(y, v):
    return y[0]*v[1] - y[1]*v[0]


def normal(label):
    _, i, shift = label
    sign = (-1 if shift % 2 else 1)
    return tuple(sign * b for b in u[i])


def cross(left, right):
    n, m = normal(left), normal(right)
    b, c = z[left[0]], z[right[0]]
    d = det(n,m)
    assert abs(d) > 0
    y = ((b*m[1] - c*n[1])/d, (c*n[0] - b*m[0])/d)
    assert (dot(y,n)-b).contains(0) and (dot(y,m)-c).contains(0)
    # Store both exact defining equalities, not deduced from interval overlap.
    eq = {left[1]:left[0],right[1]:right[0]}
    assert len(eq)==2
    for i in range(3):
        for mask in sets:
            if eq.get(i) != mask:
                assert abs(abs(dot(y,u[i]))-z[mask]) > 0
    assert y[1] > 0
    return y, eq


def boundary():
    corners = [cross(l,r) for l,r in zip(labels,labels[1:])]
    ang = [arb.atan2(y[1],y[0]) for y,_ in corners]
    assert 0 < ang[0] and ang[-1] < pi
    assert all(t < s for t,s in zip(ang,ang[1:]))
    return corners + [(tuple(-t for t in corners[0][0]),corners[0][1])], ang+[ang[0]+pi]


def blocker(m, j, pt):
    y, eq = pt
    return eq.get(j) == m or abs(dot(y,u[j])) < z[m]


def exclude(m, lo, hi, depth=0):
    # A common blocker on both endpoints works throughout by convexity.
    if any(blocker(m,j,lo) and blocker(m,j,hi) for j in sets[m]):
        return 1
    assert depth < 32
    mid = (tuple((l+h)/2 for l,h in zip(lo[0],hi[0])), {})
    return exclude(m,lo,mid,depth+1) + exclude(m,mid,hi,depth+1)


def segments(corners):
    count = 0
    for k,(m,i,shift) in enumerate(labels[1:]):
        lo,hi = corners[k:k+2]
        assert det(lo[0],hi[0]) > 0
        assert i in sets[m] and lo[1][i] == hi[1][i] == m
        for pt in [lo,hi]:
            assert dot(pt[0],normal(labels[k+1])) > 0
        for j in sets[m]:
            if j==i:
                continue
            v, w0 = dot(lo[0],u[j]), dot(hi[0],u[j])
            assert v*w0 > 0
            assert (lo[1].get(j)==m or abs(v)>z[m])
            assert (hi[1].get(j)==m or abs(w0)>z[m])
        for B in sets:
            if B!=m:
                count += exclude(B,lo,hi)
    print("Certified boundary: 11 edges, 11 corners, no triple hits on this boundary")
    print(f"Other-set exclusions: {count} subsegments")


def rejection(angles):
    # Integrate a lower step function for the acceptance probability.
    N = 4096
    lower = arb(0)
    for k,(m,i,shift) in enumerate(labels[1:]):
        origin = x[i]+shift*pi
        l, h = angles[k]-origin, angles[k+1]-origin
        assert -pi/2 < l < h < pi/2
        step = (h-l)/N
        total = arb(0)
        for j in range(N):
            lo,hi = l+j*step,l+(j+1)*step
            c = lo.cos() if lo>0 else hi.cos() if hi<0 else arb(1)
            total += 1-(-(z[m]/c)**2/2).exp()
        lower += total * step / pi
    assert 1-lower < arb(99095)/100000 < a
    print(f"Acceptance lower sum: {11*N} intervals, F < 0.99095 < 0.991")


def second(corners, v, eta):
    # v is a velocity in normalized weights, so the t velocity equals alpha*v.
    val = arb(0)
    for k,(l,r) in enumerate(zip(labels,labels[1:])):
        y = corners[k][0]
        A,i,_ = l
        B,j,_ = r
        n,m = normal(l),normal(r)
        c,s = dot(n,m),det(n,m)
        p,q = det(n,y),det(m,y)
        if A==B:
            assert s<0 and p<0 and q>0
        else:
            assert s>0 and (A&B) in [A,B]
        ha = a*lambdas[A] * sum(v[h] for h in sets[A])
        hb = a*lambdas[B] * sum(v[h] for h in sets[B])
        d = eta[i]-eta[j]
        plain = c*(ha*ha+hb*hb) - 2*ha*hb + 2*d*(q*ha-p*hb)+p*q*d*d
        f,g = ha+z[B]*d/s,hb+z[A]*d/s
        split = (1+c)*(f-g)*(f-g)/2 - (1-c)*(f+g)*(f+g)/2 + z[A]*z[B]*d*d
        assert abs(plain-split) < arb("1e-40")
        val += (-dot(y,y)/2).exp() * plain/(pi*s)
    return val


def check():
    corners, angles = boundary()
    segments(corners)
    rejection(angles)
    zero = (0,0,0)
    A = ((1,0,-1),zero)
    B = ((0,1,-1),zero)
    C = (zero,(0,1,0))
    D = (zero,(0,0,1))
    def mix(P,Q,s=1):
        return tuple(tuple(x+s*y for x,y in zip(u,v)) for u,v in zip(P,Q))
    def value(pair):
        return second(corners,*pair)
    for name,P,Q,den1,den2 in [("weights",A,B,10,1000),("angles",C,D,20000,100000000)]:
        left, right = value(P), value(Q)
        off = (value(mix(P,Q)) - left - right) / 2
        assert left < -arb(1)/den1
        assert left*right - off*off > arb(1)/den2
        print(f"{name}: first entry < -1/{den1}, determinant > 1/{den2}")
    joint = value(mix(A,D,40))
    assert arb(9)/10 < joint < arb(92)/100
    print("Joint variation: 0.90 < F'' < 0.92")


if __name__=="__main__":
    check()
