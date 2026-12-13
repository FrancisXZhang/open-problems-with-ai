"""Small exact checks of the support enumeration used in notes 09 and 10.
Only combinatorial and rational inequalities are checked here.
"""
from itertools import combinations,product
from fractions import Fraction as F

def verify(value,*msg):
    if not value:
        raise AssertionError(msg)

def components(n,edges):
    comp=[{i} for i in range(n)]
    for i,j in edges:
        s=comp[i]|comp[j]
        for k in s:
            comp[k]=s
    return {tuple(sorted(s)) for s in comp}

def check_graphs():
    total=large=pair=0
    for n in range(2,7):
        possible=list(combinations(range(n),2))
        for mask in range(1<<len(possible)):
            edges={p for j,p in enumerate(possible) if (mask>>j)&1}
            deg=[sum(i in p for p in edges) for i in range(n)]
            d=max(deg)
            common=sum(1 for i,j in possible if (i,j) not in edges for k in range(n)
                       if tuple(sorted((i,k))) in edges and tuple(sorted((j,k))) in edges)
            verify(2*common<=2*d*len(edges),'common neighbors',edges)
            groups=components(n,edges)
            if max(map(len,groups))>=3:
                large+=1
                for group in groups:
                    if len(group)>1:
                        for e in (e for e in edges if set(e)<=set(group)):
                            # Any prescribed edge can serve as the start of a connected expansion.
                            seen=set(e)
                            while True:
                                grown=seen.union(*(set(p) for p in edges if set(p)&seen))
                                if grown==seen:
                                    break
                                seen=grown
                            verify(seen==set(group),'witness edge',mask,e)
            elif len(edges)==1:
                pair+=1
                strong=next(iter(edges))
                for j,k in product(range(1,n),repeat=2):
                    for a in possible:
                        orig={(0,j),(0,k),a}
                        if len(orig)==1:
                            continue
                        verify(any(set(e)-set(strong) for e in orig if e!=strong),'missing free vertex',n,strong,orig)
            total+=1
    print('PASS 09/10 graphs, common neighbors, free endpoints:',total,'larger blocks:',large,'one edge:',pair)

def exponents():
    count=0
    for h in range(3,9):
        for r in (F(1,10),F(2,3),F(99,100),1-F(1,10**20)):
            for j in range(101):
                s=r*j/100
                g=F(h)/(1+(h-1)*s)-2/(1+s)
                verify(g==(h-2)*(1-s)/((1+(h-1)*s)*(1+s)),'exponent')
                verify(g>= (1-r)/16,'gap')
                verify(g-500*(1-r)/(64*500)>=(1-r)*F(3,64),'smoothing')
                count+=1
    print('PASS 10    component exponent checks:',count)

if __name__=='__main__':
    check_graphs()
    exponents()
