"""Three-variable exponent certificate up to 0.51 for weights and correlations.
Intervals only. A grid cell is discarded only with an inequality valid
throughout that cell. Endpoints use units of 1/S. No floating-point input.
"""
S=1000*1024
DELTA=S//1000
SLACK=S//50
LIMIT=S*51//100
def ceil_div(n,d):
    return (n+d-1)//d

def certify(mask):
    strong=[mask>>j & 1 for j in range(3)]
    stack=[((S,S,S)+tuple(DELTA if f else 0 for f in strong),
            (S+LIMIT,S+LIMIT,S+LIMIT)+tuple(LIMIT if f else DELTA for f in strong),0)]
    kept=outside=depth=0
    mingap=S
    while stack:
        lo,hi,d=stack.pop()
        depth=max(depth,d)
        x,y,z,r,s,t=lo
        X,Y,Z,R,B,T=hi
        if x>Y or x>Z or y>Z:
            outside+=1
            continue
        # x<=y<=z. Tighten without dropping a feasible point.
        X=min(X,Y,Z)
        Y=min(Y,Z)
        y=max(x,y)
        z=max(y,z)
        # Edge costs use upper coordinates, lower correlations.
        e=Y+ceil_div(X*(S-r),S+r)
        f=Z+ceil_div(X*(S-s),S+s)
        g=Z+ceil_div(Y*(S-t),S+t)
        if any(active and bound<2*S for active,bound in zip(strong,(e,f,g))):
            outside+=1
            continue
        if not strong[0]: e=10*S
        if not strong[1]: f=10*S
        if not strong[2]: g=10*S
        # Product of density factors, rounded down.
        a=S*S//(S+R+B)
        b=S*S//(S+R+T)
        c=S*S//(S+B+T)
        singles=(a*x+b*y+c*z)//S
        leader=(a+b+c-S)*x//S+z
        # Choose a strong pair. The two remaining edges limit the options.
        target=min(e+min(Z-S,f-2*S,g-2*S),
                   f+min(Y-S,e-2*S,g-2*S),
                   g+min(X-S,e-2*S,f-2*S))
        gap=min(singles,leader)-target
        if gap>=SLACK:
            kept+=1
            mingap=min(mingap,gap)
            continue
        lo=(x,y,z,r,s,t)
        hi=(X,Y,Z,R,B,T)
        widths=[h-l for l,h in zip(lo,hi)]
        k=widths.index(max(widths))
        m=(lo[k]+hi[k])//2
        if m<=lo[k] or d>120:
            raise ArithmeticError((lo,hi,(singles,leader,target)))
        stack.append((lo[:k]+(m,)+lo[k+1:],hi,d+1))
        stack.append((lo,hi[:k]+(m,)+hi[k+1:],d+1))
    print('mask',mask,'certified',kept,'outside',outside,
          'max depth',depth,'minimum certified gap units',mingap,flush=True)
    return kept,outside
if __name__=='__main__':
    sums=[certify(mask) for mask in range(1,8)]
    print('total certified',sum(k for k,n in sums),'outside',sum(n for k,n in sums))
    print('scale',S,'minimum required gap units',SLACK)
