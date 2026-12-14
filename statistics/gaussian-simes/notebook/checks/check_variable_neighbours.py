"""Local tests for Notes 448–458. No proof of the asymptotic theorem."""
from fractions import Fraction as F
from itertools import product
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 192


def powers():
    count = 0
    for k in range(1, 32):
        theta = F(k, 64)
        for j in range(1, 64 - 2*k):
            gamma = F(j, 128)
            lam = F(1,2) + theta + gamma
            decay = 100*(1/theta + 1/gamma + 1/(1-lam))
            kap = 1/theta-1
            halfwidth = F(1,2)+theta+gamma/4
            width = halfwidth + gamma/4
            noise = width + gamma/4
            order = -(-30 // gamma)
            assert lam < 1 and kap > 1 and kap*theta == 1-theta
            assert 0 < halfwidth < width < noise < lam
            assert min(decay*r for r in (1-lam, gamma, theta)) >= 100
            assert (lam-noise-1/decay)*order >= 7
            for r in (theta, (theta+lam)/2, lam):
                # corr = time**(-r), so the inverse power must cover time*corr.
                assert kap*r >= 1-r and (1-r)*decay >= 100
            count += 1
    print("Rational exponent schedules:", count)


def weights():
    # Arbitrary bipartite adjacency, without any Gram constraints. Only check selection.
    # Scale the charges by 1/16. The deletion threshold is 3/16.
    cases = deletions = 0
    for x in product((0,1,2,5),repeat=3):
        for y in product((0,1,3,4,6),repeat=2):
            for graph in product(range(4), repeat=3):
                load = [sum(y[j] for j in range(2) if mask >> j & 1)
                        for mask in graph]
                cost = sum(xi*li for xi,li in zip(x,load))
                reverse = sum(y[j]*sum(xi for xi,mask in zip(x,graph)
                                     if mask >> j & 1) for j in range(2))
                assert cost == reverse
                removed = sum(xi for xi,li in zip(x,load) if li > 3)
                assert 3*removed <= cost
                # Maximal possible loss from reducing a good row's strong neighbours.
                for i in range(3):
                    if load[i] <= 3:
                        assert sum(y[j] for j in range(2) if not graph[i] >> j & 1) >= sum(y)-3
                cases += 1
                deletions += removed > 0
    print("Simultaneous scores, configurations and positive deletions:",cases,deletions)


def schedules():
    # Finite toy model for staggered entry. At each time a score is zero or 2^t.
    # Its mean is one on the uniform grid. Restricted means decrease on each prefix.
    # Compute the payment at the first crossing directly by averaging over all atoms.
    nodes = 32
    count = 0
    choices = [(a,b) for a in range(1,6) for b in range(2)
               if a+b <= 5]
    for entries in product(choices, repeat=3):
        scores = [[0]*nodes for _ in range(6)]
        for (a,b),mass in zip(entries,(1,2,3)):
            for step in range(a,6):
                power = step+b
                for index in range(nodes-nodes//(2**power),nodes):
                    scores[step][index] += mass*(2**power)
        for size in (5, 17, 25, 31, 32):
            budget = 0
            for (a,b),mass in zip(entries,(1,2,3)):
                budget += mass*(2**(a+b))*max(0,size-nodes+nodes//(2**(a+b)))
            for threshold in (3, 9, 18, 36, 54, 90):
                payment = sum(next((s[index] for s in scores if s[index]>=threshold),0)
                              for index in range(size))
                assert payment <= budget
                count += 1
    print("Staggered first-crossing payments on a discrete grid:",count)


def kernels():
    # Use z(t)=G^{-1}(exp(-t)) in an exact ball enclosure. Move the noise at t
    # and integrate over an earlier u, as distinct from the fixed-centre case.
    root = arb(2).sqrt()
    def z(a):
        return root*(-arb(a)).exp().erfcinv()
    def risk(v):
        return 2*(-v*v/2).exp()/((2*arb.pi()).sqrt()*(v/root).erfc())
    def density(x,mu,sigma):
        r = (x-mu)/sigma
        return (-r*r/2).exp()/((2*arb.pi()).sqrt()*sigma)
    total = 0
    for a, num, width in product((20, 100, 250),(10,25,50),(0,2,5,8)):
        t = a+width
        sigma = (arb(num)/100).sqrt()
        b = (1-sigma*sigma).sqrt()
        mu = b*z(a)
        bt = mu/z(t)
        st = (1-bt*bt).sqrt()
        for earlier in (1,2,3):
            u = t-earlier
            centre = bt*z(u)
            delta = (centre-mu)/sigma
            c = st/sigma
            for j in range(-6,7):
                y = arb(j)/2
                x = mu + sigma*y
                assert x>0
                lhs = (density(x,centre,st)/density(x,mu,sigma)).log()
                rhs = -c.log() + (y*y-(y-delta)**2/(c*c))/2
                assert lhs.overlaps(rhs) and abs(lhs-rhs) < arb("1e-42")
                deriv = (x/root).erfc()*arb(u).exp()*bt*(
                    density(z(u),bt*x,st)-density(z(u),-bt*x,st))
                layer = bt*risk(z(u))/risk(x)*(
                    density(x,centre,st)-density(x,-centre,st))
                assert deriv.overlaps(layer) and abs(deriv-layer)<arb("1e-42")
                total += 1
    print("Moving Gaussian scales, two interval identities per sample:",total)


def group_counts():
    count = 0
    # Replace astronomical group sizes by small positive integers, keep all cases.
    for g,b,k in product(range(1,6), repeat=3):
        first = list(product(range(g),range(b),range(k)))
        indices = first + [None]*len(first)
        m = len(indices)
        seen = [0]*4
        for i,x in enumerate(indices):
            for j,y in enumerate(indices):
                if x is not None and y is not None and x[0]==y[0]:
                    seen[int(x[1]!=y[1])] += 1
                elif i==j:
                    seen[3] += 1
                else:
                    seen[2] += 1
                count += 1
        expected = [F(1,4*g*b),F(b-1,4*g*b),1-F(1,4*g)-F(1,2*m),F(1,2*m)]
        assert all(c == m*m*r for c,r in zip(seen,expected))
    assert 32*arb(2).log()>12 and 2*arb(2).log()>1
    print("Ordered pairs in finite versions of the three-scale construction:",count)


def thinning():
    # Three labels. Enumerate all sampling masks and all nonempty sets at a fixed hit.
    # Integer units: retention probabilities /4, original masses 3, 6, 12.
    # Cases need not meet the large-system hypothesis of the application.
    count = 0
    mass = (3, 6, 12)
    for probs in product(range(1,5),repeat=3):
        retained = [4*w//p for w,p in zip(mass,probs)]
        assert all(w*p == 4*u for w,p,u in zip(retained,probs,mass))
        for active in product((0,1),repeat=3):
            if not any(active):
                continue
            mean = sum(w*a for w,a in zip(mass,active))
            total = first = var = mass_of_pairs = low = 0
            for mask in product((0,1),repeat=3):
                prob = 1
                for p,i in zip(probs,mask):
                    prob *= p if i else 4-p
                wts = [i*w for i,w in zip(mask,retained)]
                got = sum(w*a for w,a in zip(wts,active))
                total += prob
                first += prob*got
                var += prob*(got-mean)**2
                if 4*got < 3*mean:
                    low += prob
                mass_of_pairs += prob*sum(min(wts[i],wts[j])
                                           for i in range(3) for j in range(i))
                count += 1
            cap = max([w for w,p,a in zip(retained,probs,active) if p<4 and a] or [0])
            assert total == 64 and first == total*mean
            assert var <= total*cap*mean and low*mean**2 <= 16*var
            assert 4*mass_of_pairs == total*sum(min(mass[i]*probs[j], mass[j]*probs[i])
                             for i in range(3) for j in range(i))
    print("Retention masks at a fixed crossing, exact cases:",count)
    # With log G < 16 n^2 and n >= 2^18 the collision estimate is <= exp(-n^4/4).
    assert arb(2).log() > arb(2)/3
    assert 2048*17 + 1 < 35000
    assert F(8+2*35000,2**18) < F(2,3)-F(1,4)


if __name__ == "__main__":
    powers()
    weights()
    schedules()
    kernels()
    group_counts()
    thinning()
    print("PASS: finite comparisons only")
