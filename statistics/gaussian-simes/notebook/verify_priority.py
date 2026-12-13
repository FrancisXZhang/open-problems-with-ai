"""Exact finite checks of discrete counterparts to 161--164. Standard library."""
from fractions import Fraction as F
from itertools import product


def check(test):
    if not test:
        raise ArithmeticError("Exact check failed")


def slots():
    """Trajectory locations are integers; slot costs, mass and speed ratios are exact.
    D_i(u,l) consists of points within radius l of the translated integer set B_i.
    We also test rational service rates, and check the real l interval via jumps.
    """
    patterns = [((0,), (0,), (0,)), ((-1, 0, 1), (0, 1), (-1, 0)),
                ((-1, 1), (0,), (-1, 0, 1)), ((-1,), (0, 1), (1,))]
    cases = points = blocked = multi = endpoints = 0
    for v in product((-2, -1, 0, 1, 2), repeat=3):
        cost = [max([1]+[abs(v[j]-v[i]) for i in range(j)]) for j in range(3)]
        for extra in (False, True):
            # Require cost>=1 and >= each earlier relative speed. lambda=1/cost.
            den = 2
            costs = [den*x + int(extra and j%2==0) for j,x in enumerate(cost)]
            for k in product((1,2,3), repeat=3):
                t = [x*y for x,y in zip(k,costs)]  # mass in half units
                W = (sum(t)+den-1)//den
                for B in patterns:
                    used = {}
                    for j in range(3):
                        for z in B[j]:
                            served = 0
                            prior = set()
                            for u in range(W):
                                y = z+v[j]*u
                                if (u,y) in used:
                                    blocked += 1
                                    prior.add(used[u,y])
                                    continue
                                used[u,y] = j
                                # Distances are integer. Check all real l in [0,u].
                                distances = [min(abs(y-v[i]*u-z0) for z0 in B[i])
                                             for i in range(j+1)]
                                for l in range(u+1):
                                    mass = sum(t[i] for i in range(j+1) if distances[i]<=l)
                                    check(mass>den*l)
                                    if l<u:
                                        check(mass>=den*(l+1))
                                        endpoints += (mass==den*(l+1))
                                served += 1
                                if served == k[j]:
                                    break
                            check(served==k[j])
                            multi += (len(prior)>1)
                    check(len(used)==sum(k[j]*len(B[j]) for j in range(3)))
                    points += len(used)
                    cases += 1
    check(endpoints>0 and multi>0)
    print("161-162 slot models, allocations, prior collisions, two prior labels, tight interval ends")
    print(cases,points,blocked,multi,endpoints)


def center():
    """Independent uniforms. Verify the central formula conditional on all central labels."""
    cases = 0
    for n in range(1,7):
        for values in product((1,2),repeat=n):
            for d,w in ((1,0),(2,1),(1,3)):
                scale = sum(values)+d+w
                delta, W = F(d,scale), F(w,scale)
                alpha = 1-delta
                total = F(0)
                for mask in product((0,1),repeat=n):
                    if not any(mask):
                        continue
                    restricted = F(sum(x for x,b in zip(values,mask) if b),scale)
                    total += (-1)**(sum(mask)-1)*delta**sum(mask)*(delta+W+restricted)
                check(total==delta+W*(1-alpha**(n-1)))
                cases+=1
    print("163 central inclusion-exclusion",cases)


def masks(indices):
    return [tuple(i for i,b in zip(indices,m) if b)
            for m in product((0,1),repeat=len(indices)) if any(m)]


def boundary():
    """Enumerate limiting independent boundary probabilities as exact rational volumes.
    The old p-values use a common denominator N, so the other coordinates are
    integrated by a single midpoint on each grid cell of side 1/N.
    """
    cases = cells = 0
    for n in range(1,5):
        H=tuple(range(n))
        for t in product((1,2),repeat=n):
            N = sum(t)+2
            groups=masks(H)
            weight={s:sum(t[i] for i in s) for s in groups}
            own=[0]*n
            credited=[0]*n
            independent=0
            for l in H:
                rem=[i for i in H if i!=l]
                for vals in product(range(N),repeat=n-1):
                    p=dict(zip(rem,vals))  # true p is (val+1/2)/N
                    active=[]
                    for s in groups:
                        if l not in s:
                            continue
                        q=weight[s]
                        inside=masks([i for i in s if i!=l])
                        outside=masks([i for i in H if i not in s])
                        if any(p[i]>=q for i in s if i!=l):
                            continue
                        if any(max(p[i] for i in a)<weight[a] for a in inside):
                            continue
                        if any(max(p[i] for i in a)<q+weight[a] for a in outside):
                            continue
                        active.append(s)
                        own[l]+=1
                        for i in s:
                            credited[i]+=1
                        independent+=q
                    cells+=1
                    check(len(active)==int(all(max(p[i] for i in a)>=weight[a] for a in masks(rem))))
            check(all(credited[i]==N**(n-1) for i in H))
            check(all(own[i]*N==(N-sum(t)+t[i])*N**(n-1) for i in H))
            check(independent==sum(t)*N**(n-1))
            cases+=1
    print("164 boundary models, conditional cells",cases,cells)


if __name__ == "__main__":
    slots()
    center()
    boundary()
