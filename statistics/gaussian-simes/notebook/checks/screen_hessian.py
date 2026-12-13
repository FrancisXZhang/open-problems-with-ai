from polar_hessian import *
def used(s,n):
    M=np.zeros((len(s),n))
    for i,(S,*_) in enumerate(s):
        M[i,list(S)]=1
    return np.linalg.matrix_rank(M-M.mean(axis=1)[:,None],tol=1.e-9)
def screen(n,N,seed):
    rng=np.random.default_rng(seed)
    D=np.eye(n)-np.roll(np.eye(n),1,axis=1)
    P=np.block([[D,np.zeros((n,n))],[np.zeros((n,n)),np.eye(n)]])
    b=np.full(6,np.inf)
    z=[None]*6
    cnt=np.zeros((3,7),dtype=int)
    for k in range(N):
        x,w,a=sample(n,rng)
        if k%3==0:a=.05
        try:f,g,Q,s=evaluate(x,w,a,0)
        except ValueError as err:raise err
        j=0 if a==.05 else 1 if a<.5 else 2
        rank=used(s,n)
        if rank<n-1:continue
        cnt[j,0]+=1
        d=gap_hessian(Q)
        h=P@Q@P.T
        val=np.array([d.sum(),max(d),np.linalg.eigvalsh(h[:n,:n])[-1],np.diag(h).max(),np.linalg.eigvalsh(h)[-1],np.sum((g[n:])**2)])
        cnt[j,1:]+=(val<=1.e-10)
        for l in np.nonzero(val<b)[0]:
            b[l]=val[l]
            z[l]=x/pi,w,a,val.copy()
    print(n,cnt.tolist(),b,flush=True)
    for i in [0,1,2,4]:
        if b[i]<1.e-10:print(i,z[i],flush=True)
if __name__=='__main__':
    for n,N in [(3,1200),(4,1100),(5,500),(7,240)]:
        screen(n,N,331)
