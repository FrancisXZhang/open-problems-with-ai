"""Exact finite checks of indicator formulas from notes 54 through 56.

Only thresholds involving item i can affect p_i. Their order is determined by
the weak order of the other two masses. Test every such order, including ties,
and use the right endpoint as representative of each (left,right] interval.
The proof that these cells suffice is given in 57, not by floating point tests.
"""
from itertools import product

def accept(p, t):
    # Subset definition, independent of sorting or strip decompositions.
    for mask in range(1,1<<len(t)):
        ix = [i for i in range(len(t)) if (mask >> i) & 1]
        if max(p[i] for i in ix) <= sum(t[i] for i in ix):
            return False
    return True

def cells(i, t):
    ranks = {sum(t[k] for k in range(3) if (mask >> k) & 1)
             for mask in range(1,8) if (mask >> i) & 1}
    return sorted(ranks | {sum(t)+1})

def check(t, p):
    T,x,y = t
    a,V = T+x+y,x+y
    r,s,u = p
    E,F,H = r>a,s>a,u>a
    A = accept(p,t)
    small = accept((s,u),(x,y))
    merged = accept((r,u),(T+x,y))
    # 54 (1), (2), taking i=1, j=2.
    if F and a-x<r<=a and u>y:
        assert A
        if u<=a:
            assert not merged
    if merged and not A:
        assert E or H
        if H:
            assert r>T+x and s<=x
        if E:
            assert s<=x or (y<u<=x+y and s<=x+y)
    if E and not A:
        assert s<=V or u<=y
    # 54 (3) and the two-item baseline.
    C = (E and s>x+y) or (F and r>T+y)
    B1 = E and x<s<=x+y
    B2 = F and T<r<=T+y
    D = T<r<=a and x<s<=a and max(r,s)>a-y
    assert sum((C,B1,B2,D))<=1
    assert A==sum((C and u>y,B1 and u>x+y,B2 and u>T+y,D and H))
    assert accept((r,s),(T,x+y))==C+B2
    # 55 (1). Clear the denominators V in the terms which include x,y.
    m2,m3 = u>V,s>V
    assert V*small==x*((s>V)+(s<=V and m2))+y*((u>V)+(u<=V and m3)) \
                    -V*((s<=x and m2)+(u<=y and m3))
    # 55 (3) and both forms of the correction.
    v = a-r
    U2,U3 = 0<=v<x and F,0<=v<y and H
    C2,C3 = U2 and u<=y,U3 and s<=x
    G2,G3 = x<=v<V and F and a-x<u<=a,y<=v<V and H and a-y<s<=a
    def overlap(l,h):
        return l<=v<h and F and H
    n = overlap(x,V)+overlap(y,V)-overlap(0,V)
    assert n==overlap(y,V)-overlap(0,x)
    L = overlap(0,x)-(y<=v<V and H and s>a-y)
    assert G2+G3+n==G2-L
    assert A==(E and small)+U2+U3-C2-C3+G2-L

def main():
    if not __debug__:
        raise RuntimeError("Assertions are needed.")
    orders = cells_checked = 0
    for t in product((1,2,3),repeat=3):
        if set(t)!=set(range(1,max(t)+1)):
            continue
        orders += 1
        for p in product(*(cells(i,t) for i in range(3))):
            check(t,p)
            cells_checked += 1
    assert orders==13
    print("weak orders of masses", orders)
    print("indicator cells checked", cells_checked)
    print("54 merge inclusions, 54 (3) disjoint union and two-item baseline: pass")
    print("55 (1), (3) and both overlap identities: pass")
    print("No check of Gaussian bounds or limits by this script.")

if __name__=="__main__":
    main()
