"""Rational finite checks for notes 31 to 34. No floating point or Gaussian quadrature."""
from itertools import product
from fractions import Fraction as Q

def require(cond):
    if not cond: raise ArithmeticError("failed inequality")

def constants():
    for h,eta,gamma,low,high,contact in (
        ('.88','.37','.34','.765','.77','.76'),
        ('.74','.26','.24','.66','.67','.65')):
        h,eta,gamma,low,high,contact=map(Q,(h,eta,gamma,low,high,contact))
        require(0<contact<low<high and high**2/2<gamma<eta<h*h/2 and h<1)
        print("exponent gaps",h,*[str(x) for x in (h*h/2-eta,eta-gamma,gamma-high*high/2)])
    r1,s1,t1=map(Q,('.28','.96','.48'))
    r2,s2,t2=map(Q,('.43','.9','.52'))
    for r,s,t,lo,hi,X,d in (
        (r1,s1,t1,'.64','.65','1.1','.34'),
        (r2,s2,t2,'.54','.545','1.04','.24')):
        lo,hi,X,d=map(Q,(lo,hi,X,d))
        require(1-r*r>=s*s and t+s*lo>1 and r*X+hi<1 and X<t/r and hi*hi/2<d)
        print("projection gaps",r,t+s*lo-1,1-r*X-hi)
    require((1-r1)/(1+r1)==Q('.75')**2 and Q('.75')>Q('.74'))
    require((1-r2)/(1+r2)<Q('.64')**2)
    require(t1/s1**2<Q('.76'))
    require((t1/s1+t2/s2)/(2*s2)<Q('.60'))
    require((1-Q('.28')**2)==Q('.96')**2)
    require(2*Q('.48')>Q('.49'))
    require(Q('.48')>Q(1,14) and Q(1,12)>Q(1,14))
    # note 32: leading coefficient g(0) is in [3/4,1], since 2<pi<22/7.
    require(Q(3,4)/2-Q(1,10)>Q(1,5))
    require(Q(1,2)*Q(1,4)-Q(1,16)>0 and Q(3,2)**2>2)

def layer():
    # Exact integral in note 31 (3) for arbitrary rational tails,
    # including configurations with ties and atoms outside S below F.
    grid=[Q(i,5) for i in range(6)]
    count=0
    for w0 in ((1,1,1,1),(1,3,2,4),(1,1,7,1000)):
        w=[Q(t,sum(w0)) for t in w0[1:]]
        for C in product(grid,repeat=3):
            for F in grid[:-1]:
                edges=sorted({F,Q(1),*(c for c in C if c>=F)})
                D=-F
                for l,r in zip(edges,edges[1:]):
                    M=sum(t for t,c in zip(w,C) if c>=r)
                    D+=(r-l)*M/(1-M)
                for mask in range(1,8):
                    S=[j for j in range(3) if mask>>j&1]
                    m=min(C[j] for j in S)
                    if m<F:continue
                    q=sum(w[j] for j in S)
                    W=sum(t*max(0,c-(m if j in S else F)) for j,(t,c) in enumerate(zip(w,C)))
                    delta=(q*m-F)/(1-q)
                    require(D>=delta+W)
                    for H in [Q(2,5),Q(9,10)]:
                        E=sum(t*max(0,c-H) for t,c in zip(w,C))
                        require(2*D-E>=2*delta-q*max(0,m-H)-(1-q)*max(0,F-H)+W)
                    count+=1
    print("notes 31 (3) and 32 (3)",count,"admissible cases")

def localization():
    # Testing deterministic comparison (3) before expectations. All ranks
    # tested via integer p-values in units alpha/sum(w). A local positive
    # direction can use another coordinate iff the corresponding edge is set.
    n=4
    def inds(mask):return [j for j in range(n) if (mask>>j)&1]
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
    for B in (0,1,3):
        count=0
        for w in [(1,1,1,1),(5,3,1,1)]:
            def weight(S):return sum(w[j] for j in inds(S))
            m=sum(w)
            v=m-weight(B)
            graphs=[]
            for bits in range(1<<len(pairs)):
                if B==3 and bits&1:continue
                local=[1<<i for i in range(n)]
                for k,(i,j) in enumerate(pairs):
                    if (bits>>k)&1:
                        local[i]|=1<<j;local[j]|=1<<i
                graphs.append(local)
            # Exhaustive all p-value intervals on equal weights. For unequal
            # weights also cover all triplets of low coordinates with at least
            # one specified grid point for the fourth.
            grid=sorted({weight(S) for S in range(1,16)}|{m+1})
            for p in product(grid,grid,grid,grid if m==4 else (1,m+1)):
                success=[S for S in range(1,16) if max(p[j] for j in inds(S))<=weight(S)]
                maximal=[0]*16
                for T in range(1,16):
                    for S in success:
                        if S&T==S:maximal[T]|=S
                S=maximal[-1]
                if not S:continue
                A=[j for j in inds(B) if p[j]<=w[j]]
                RB=int(bool(maximal[B]))
                for local in graphs:
                    bad=any(S&local[j]!=S for j in inds(S))
                    share=Q(0)
                    for i in inds(S):
                        T=maximal[local[i]]
                        if not (T>>i)&1:continue
                        if (0 in A and not ((B>>i)&1) and not (local[i]&1)):continue
                        share+=Q(w[i],weight(T))
                    upper=share-len(A)+bad*(1-RB+sum(Q(v,w[j]) for j in A))
                    require(1-RB<=upper)
                    count+=1
        print("note 33 (3), major directions",len(inds(B)),count,"nonempty cases")
if __name__=='__main__':
    constants()
    layer()
    localization()
