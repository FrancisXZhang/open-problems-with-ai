"""Decision trees for the positive-radius examples of Notes 557-558.
For a proposed split, certify every candidate first wrong inclusion by a
strict, outward-rounded inequality between Gaussian quantiles at level a0.
"""
from itertools import combinations
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 192
pi = arb.pi()
root = arb(2).sqrt()


def z(p):
    return root*(1-p).erfinv()


def G(x):
    return (x/root).erfc()


def bit(i):
    return 1 << i


def example(degrees, integers, per_cent, radius_units, witness):
    n = len(integers)
    idx = range(n)
    full = (1<<n)-1
    level = arb(per_cent)/100
    radius = arb(radius_units)/10000
    buf = 8*radius
    theta = [d*pi/180 for d in degrees]
    ss = [[abs((x-y).sin()) for y in theta] for x in theta]
    members = [[i for i in idx if mask & bit(i)] for mask in range(full+1)]
    wt = [arb(sum(integers[i] for i in row))/sum(integers) for row in members]
    b = [None]+[z(level*wt[mask]) for mask in range(1,full+1)]
    assert all(ss[r][s]>0 for r,s in combinations(idx,2))

    def allowed(L,U,k,prior):
        optional = U ^ L ^ bit(k)
        sub = optional
        count = 0
        while sub:
            # T contains L, excludes k, and omits the nonempty set sub as well.
            T = U ^ bit(k) ^ sub
            assert (T & L)==L and (T & bit(k))==0
            for l in members[sub]:
                # l fails at the current cutoff. Those omitted on earlier
                # branches failed at their recorded, possibly larger cutoffs.
                cut = {}
                for r in members[full^T]:
                    if r==l:
                        cut[r] = U
                    elif r in prior:
                        cut[r] = prior[r]
                    else:
                        cut[r] = T | bit(r)
                    assert (cut[r] & T)==T and cut[r]!=T
                ok = False
                for r,s in combinations(cut,2):
                    for h in members[T]:
                        if (ss[r][s]*(b[T]-buf) >
                            ss[h][s]*(b[cut[r]]+buf) + ss[h][r]*(b[cut[s]]+buf)):
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    return None
                count += 1
            sub = (sub-1) & optional
        return count

    def visit(L,U,prior):
        if L==U:
            return "",0
        for k in members[U^L]:
            here = allowed(L,U,k,prior)
            if here is None:
                continue
            yes = visit(L|bit(k),U,prior)
            if yes is None:
                continue
            no = visit(L,U^bit(k),prior|{k:U})
            if no is not None:
                return str(k+1)+yes[0]+no[0], here+yes[1]+no[1]
        return None

    total, gain = 0, arb(0)
    print("angles",degrees,"weights",integers,"start",per_cent,"/100, radius",radius_units,"/10000")
    for j in idx:
        ans = visit(bit(j),full,{})
        assert ans is not None
        word,count = ans
        assert len(word)==2**(n-1)-1
        print(f"  root {j+1} preorder {word}, exclusions {count}")
        total += count
        k = int(word[0])-1
        co = abs((theta[j]-theta[k]).cos())
        rlo,rhi = co-2*radius,co+2*radius
        if not (rlo>0 and rhi<1):
            continue
        lamlo = rlo*rlo/(2*(1-rlo*rlo))
        lamhi = rhi*rhi/(2*(1-rhi*rhi))
        A,B,U = b[full],b[full^bit(k)],z(wt[bit(j)])
        H = U*U*(1-A*A/(1-rhi*rhi))-A*A-B*B
        if H>0:
            factor = level*wt[bit(j)]**2*wt[bit(k)]/wt[full^bit(k)]
            gain += factor*(-lamhi*(A*A+B*B)).exp()*(1-(-lamlo*H).exp())
    loss = n*n*G(arb(8))
    assert gain>0 and loss<arb("1e-13")
    floor = int(((gain-loss)*10**6).floor().unique_fmpz())
    assert floor < (gain-loss)*10**6 < floor+1 and floor>0
    print(f"  exclusions {total}, (alpha-F)/(1-alpha) > {floor}/1000000")
    # A sample perpendicular to the omitted reference i, at the starting level.
    # i is outside, k is retained initially but must be dropped.
    i,k = witness
    T = full ^ bit(i) ^ bit(k)
    length = (b[full^bit(i)]-b[full]/10)/ss[i][k]
    assert length>0 and b[full]<length*ss[i][k]<b[full^bit(i)]
    assert all(length*ss[i][h]>b[T] for h in members[T])
    print(f"  strict sample in reference plane: omit {i+1}, then drop {k+1}")
    return floor


if __name__=="__main__":
    data = [
        ([0,74,104,150],[8,7,4,4],(0,3),[(90,2),(95,20)]),
        ([0,32,56,124,148],[3,2,2,2,3],(2,1),[(97,5),(98,13)]),
        ([0,28,60,86,126,148],[9,4,5,5,7,5],(4,5),[(97,1),(98,10)])]
    minimum = min(example(x,w,a,d,p) for x,w,p,pairs in data for a,d in pairs)
    print("Minimum certified coefficient in millionths:",minimum)
