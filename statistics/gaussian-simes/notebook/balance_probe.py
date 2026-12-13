"""Exploratory cyclic balance and second variation diagnostics for rank two."""
from polar_hessian import evaluate, sample, gap_hessian, np, pi

def balanced(n, sw):
    edges=set()
    for S,T,i,j,D,L,R in sw:
        if len(S)==n: continue
        l=[x for x in S if (x-1)%n not in S]
        r=[x for x in S if (x+1)%n not in S]
        if len(l)!=1 or len(r)!=1: raise ValueError(S)
        edges.add(((l[0]-1)%n,r[0]))
    for i in [0,1]:
        reached={0}
        for j in range(n):
            reached |= {e[1-i] for e in edges if e[i] in reached}
        if len(reached)<n:return False
    return True

def stats(n,N,rng):
    counts=np.zeros(9,int)
    top=np.full(4,np.inf)
    for k in range(N):
        x,w,a=sample(n,rng)
        if k%4==0:a=.05
        if k%4==1:a=1-rng.uniform(.0005,.2)
        f,g,Q,sw=evaluate(x,w,a,0)
        if not balanced(n,sw):continue
        H=gap_hessian(Q)
        er=np.max(abs(g[:n]/a-1))
        h=H.max()
        D=(np.roll(x,-1)-x)%pi
        R=D/(np.roll(w,-1)+w)
        counts+=[1,H.sum()<=0,h<=0,np.min(H)<=0,H[D.argmin()]<=0,H[R.argmin()]<=0,er<=.1,h<=0 and er<=.1,np.max(np.diag(Q))<=0]
        data=np.array([H.sum()/a,h/a,H[D.argmin()]/a,H[R.argmin()]/a])
        if h<=0 and top[1]>h/a: print('all negative',x/pi,w,a,H,g,flush=True)
        top=np.minimum(top,data)
    print(n,N,counts,top,flush=True)
if __name__=='__main__':
    rng=np.random.default_rng(3551)
    for n,N in [(3,5000),(4,3500),(5,1500),(7,1000)]:
        stats(n,N,rng)
