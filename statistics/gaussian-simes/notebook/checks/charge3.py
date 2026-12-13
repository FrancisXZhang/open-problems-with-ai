from ridge_probe import *
def charge(R,t,order=22):
    """Integrate the acceptance region by classifying the first two coordinates."""
    bounds1=np.array([0,*sorted(z(v@t) for v in np.asarray([[1,0,0],[1,1,0],[1,0,1],[1,1,1]]))])
    bounds2=np.array([0,*sorted(z(v@t) for v in np.asarray([[0,1,0],[1,1,0],[0,1,1],[1,1,1]]))])
    X,W=nodes(order)
    r=R[0,1];d=1-r*r
    rc=(R[0,2]-r*R[1,2])/d;sc=(R[1,2]-r*R[0,2])/d
    sd=sqrt(1-rc*R[0,2]-sc*R[1,2])
    accept=0
    for l,h in zip(bounds1,bounds1[1:]):
        if l>0:continue
        x=(l+h)/2+(h-l)*X[:,None]/2
        p1=2*ndtr(-(l+h)/2)
        for m,u in zip(bounds2,bounds2[1:]):
            p2=2*ndtr(-(m+u)/2)
            if p1<=t[0] or p2<=t[1] or max(p1,p2)<=t[0]+t[1]:continue
            ts=t[2]
            if p1<=t[0]+t[2]:ts=max(ts,t[0]+t[2])
            if p2<=t[1]+t[2]:ts=max(ts,t[1]+t[2])
            if max(p1,p2)<=t.sum():ts=t.sum()
            zz=z(ts)
            for sign in [1,-1]:
                y=sign*((m+u)/2+(u-m)*X[None,:]/2)
                mean=rc*x+sc*y
                p=ndtr((zz-mean)/sd)-ndtr((-zz-mean)/sd)
                density=np.exp(-.5*(x*x+y*y-2*r*x*y)/d)/(pi*sqrt(d))
                w=t/t.sum()
                q=w[0]+(w[1] if m==0 else 0)
                small=z(t.sum())
                po=ndtr((small-mean)/sd)-ndtr((-small-mean)/sd)
                p=(p-po)/q+po/(q+w[2])
                accept+=((W@(density*p))@W)*((h-l)*(u-m)/4)
    return accept/(1-t.sum())

if __name__=='__main__':
    rng=np.random.default_rng(24)
    best=1.
    for trial in range(12000):
        u=rng.normal(size=(3,3))
        u/=np.linalg.norm(u,axis=1)[:,None]
        R=u@u.T
        R=R*.95+np.eye(3)*.05
        t=rng.dirichlet([.8,.8,.8])*rng.uniform(.01,.99)
        f=charge(R,t,12)
        if f<best:
            f=charge(R,t,48)
            if f<best:
                best=f;print(trial,best,R.tolist(),t,flush=True)
    print('best',best)
