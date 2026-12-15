"""Arb covers for negative equicorrelated triples, 1/3 <= r <= 7/20."""
from fractions import Fraction as F
from itertools import permutations, product
from flint import arb, ctx

if not __debug__:
    raise RuntimeError('Enable assertions.')

ctx.prec = 112
zero, one = arb(0), arb(1)
sqrt2 = arb(2).sqrt()
norm = (2*arb.pi()).sqrt()


def phi(z):
    return (-(z*z)/2).exp()/norm


def G(z):
    return (z/sqrt2).erfc()


def M0(z):
    return G(z)/(2*phi(z))


def M(z):
    # M'(z)=z M(z)-1 < 0 on the entire real line.
    return M0(z.lower()).union(M0(z.upper()))


def params(r):
    # Use monotone endpoint bounds instead of repeating r in an interval.
    def at(R):
        a = 2*R/(1-R)
        c = 1/(1+a)
        k = ((1-R)/((1+R)*(1-2*R))).sqrt()
        return a, c, k, (1-a)*k, (1+a)*k
    return tuple(p.union(q) for p, q in zip(at(r.lower()), at(r.upper())))


def sign(r, z, region):
    a, c, k, l, L = params(r)
    D = 4*a*k*k
    E = (-D*z*z/2).exp()
    mk, ml, mL = M(k*z), M(l*z), M(L*z)
    C = 2*c*k+l
    V = ml-2*c*c*mk
    if region == 1:
        # dP/dz divided by exp(delta*z^2/2).
        delta = 1-a-l*l
        Vp = l*(l*z*ml-1)-2*c*c*k*(k*z*mk-1)
        first = delta*z*(C+a*z*V)+a*(V+z*Vp)
        last = (delta-D)*z*(L+a*z*mL)+a*(mL+z*L*(L*z*mL-1))
        return first+E*last < 0
    m = M(z)
    W = 2*c*mk*(1+(1-c)*z*m)+(ml+E*mL)*(1-a*z*m)-m*(C+E*L)
    return W < 0 if region == 0 else W > 0


def cover():
    for j, (lo, hi) in enumerate([(zero, one/2), (one/2, arb(7)/10), (arb(7)/10, arb(3))]):
        stack = [(one/3, arb(7)/20, lo, hi, 0)]
        count = depth = 0
        while stack:
            a, b, c, d, n = stack.pop()
            if sign(a.union(b), c.union(d), j):
                count += 1
                depth = max(depth, n)
                continue
            if n >= 32:
                raise ArithmeticError((a,b,c,d,n))
            if 20*(b-a) > d-c:
                h = (a+b)/2
                stack.extend(((a,h,c,d,n+1),(h,b,c,d,n+1)))
            else:
                h = (c+d)/2
                stack.extend(((a,b,c,h,n+1),(a,b,h,d,n+1)))
        print('Region', j, 'boxes', count, 'max depth', depth, flush=True)


G3 = G(arb(3))


def tail(z):
    return G(z.lower()).union(G(z.upper()))


def component(t, k, s):
    # t*phi(t*s)*G(k*s) with two s derivatives.
    f, u = t*phi(t*s), tail(k*s)
    f1, u1 = -t*t*s*f, -2*k*phi(k*s)
    f2, u2 = ((t*s)**2-1)*t*t*f, -k*k*s*u1
    return f*u, f1*u+f*u1, f2*u+2*f1*u1+f*u2


def integrand(t, k, l, L, s):
    p = component(t, k, s)
    q = component(1/t, l, s)
    r = component(1/t, L, s)
    d, d1, d2 = [2*i+j+h for i,j,h in zip(p,q,r)]
    w, w1 = 2*G3-3*tail(s), 6*phi(s)
    w2 = -s*w1
    return w*d, w*d2+2*w1*d1+w2*d, d, d2


def endpoint(lo, hi, panels):
    a, c, k, l, L = params(lo.union(hi))
    t = c.sqrt()
    result, area = zero, zero
    width = one/panels
    for j in range(panels):
        left = 3+j*width
        value, _, h, _ = integrand(t,k,l,L,left+width/2)
        _, deriv, _, h2 = integrand(t,k,l,L,left.union(left+width))
        result += width*(value+width**2*deriv/24)
        area += width*(h+width**2*h2/24)
    d3 = integrand(t,k,l,L,arb(3))[2]
    return result, 2*area-G3*d3/(2*phi(arb(3)))


def endcover(panels=64):
    assert 2*G3-3*G(arb(4)) > 0
    stack = [(one/3, arb(7)/20, 0)]
    count = maxdepth = 0
    while stack:
        a,b,n = stack.pop()
        value, other = endpoint(a,b,panels)
        if value > arb(10)**-15 and other > arb(10)**-11:
            count += 1
            maxdepth = max(n, maxdepth)
            continue
        if n >= 10:
            raise ArithmeticError((a,b,value))
        h = (a+b)/2
        stack.extend(((a,h,n+1),(h,b,n+1)))
    print('At z=3, T-Gh > 1e-15 and 2h+G h\' /g > 1e-11. Parameter intervals:',count,
          'max depth:',maxdepth,'panels:',panels)


def direct_endpoint(panels=8192):
    # Direct interval ranges on rectangles, no derivatives or quadrature formulas.
    A = arb
    width = one/panels
    grid = []
    for j in range(panels):
        s = (3+j*width).union(3+(j+1)*width)
        grid.append((s, 2*G3-3*tail(s)))

    def at(s, t, k, l, L):
        return 2*t*phi(t*s)*tail(k*s)+phi(s/t)*(tail(l*s)+tail(L*s))/t

    stack = [(one/3, A(7)/20, 0)]
    count = 0
    while stack:
        lo,hi,n = stack.pop()
        _,c,k,l,L = params(lo.union(hi))
        t = c.sqrt()
        area, total = zero, zero
        for s,w in grid:
            f = at(s,t,k,l,L)
            area += f
            total += f*w
        bound = 2*area*width-G3*at(A(3),t,k,l,L)/(2*phi(A(3)))
        if total*width > A(10)**-15 and bound > A(10)**-11:
            count += 1
            continue
        if n >= 12:
            raise ArithmeticError((lo,hi,total*width,bound))
        m = (lo+hi)/2
        stack.extend(((lo,m,n+1),(m,hi,n+1)))
    print('Direct interval ranges, no derivatives:',count,'parameter intervals,',panels,'panels.')


def crossed_maps():
    # Integer grid. After scaling, use denominator d for all p-values.
    def forced(p, w, mass, den=1):
        q = mass+sum(w)
        while True:
            sel = tuple(h for h,x in enumerate(p) if x <= den*q)
            q1 = mass+sum(w[h] for h in sel)
            if q1 == q:
                return sel, q
            assert q1 < q
            q = q1

    close = far = different = 0
    for inside,outside in [((1,2,3),(1,2,3)), ((2,2,2),(1,3,4)), ((1,3,5),())]:
        for i,j,k in sorted(set(permutations(inside))):
            total = i+j+k
            images = set()
            for p in product(range(sum(outside)+total+2),repeat=len(outside)):
                S,d = forced(p,outside,total)
                _,u = forced(p,outside,i)
                _,vj = forced(p,outside,i+j)
                scaled = tuple(x*(d-j if h in S else d) for h,x in enumerate(p))
                assert forced(scaled,outside,total,d) == (S,d)
                assert forced(scaled,outside,i+k,d) == (S,d-j)
                _,up = forced(scaled,outside,i,d)
                assert up <= vj
                key = tuple(F(x,d) for x in scaled)
                assert key not in images
                images.add(key)
                delta = d-vj
                if delta <= 2*j:
                    assert 3*vj >= d and 2*(vj-u) >= delta
                    close += 1
                else:
                    assert 2*(d-j) > d and 2*(d-j-up) > delta
                    far += 1
                if forced(scaled,outside,i+j,d)[1] != d-j:
                    different += 1
    assert min(far,close,different) > 0
    print('Finite map checks:', close+far, 'near:',close,'far:',far,
          'other pair differs:',different)


def tail_constants():
    A = arb
    assert 3/sqrt2*(-A(27)/4).exp() < one/400
    assert A(3).log() < A(11)/10
    assert A(2).log() < A(7)/10 and A(2).log() > A(69)/100
    assert 1+F(18,90) == F(6,5)
    assert (A(7)/13)*(A(17)/30) < A(31)/100
    assert (A(7)/20)*(one+A(17)/90) < one
    assert G(A(26)/10) < A(2)/100
    assert (-A(27)/4).exp() < A(2)/1000
    assert 2*A(96)/100/3/A(3).sqrt() > A(36)/100
    assert (-A(7)/6).exp() > A(30)/100
    assert A(36)/100*A(3)/10*A(69)/100/(A(6)/5) > A(6)/100
    assert 2*F(1,400)/F(3,50) == F(1,12)
    assert (A(9)/4).exp() < 10
    assert A(130)/81*A(7)/5 < A(9)/4
    print('Tail constants: 1/400, 3/50, exp(9/4)<10, admissible ratio 7/5.')


if __name__ == '__main__':
    cover()
    endcover()
    tail_constants()
    crossed_maps()
    direct_endpoint()
