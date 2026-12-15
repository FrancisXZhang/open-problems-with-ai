"""Certify the continuous angle and level range for four planar tests."""
from check_flat_ends import A, ctx, need, bands
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import comb
import os
import subprocess
import tempfile
ctx.prec=128
U=10**9


def up(x):
    return int(x.upper().ceil().unique_fmpz())


def mesh_distance(N,B):
    v=A(N)*B/(10**6*A.pi())
    d=int(v.lower().floor().unique_fmpz())
    need(d>=1 and d<=v and v<d+1)
    return d


def make(folder):
    exe=Path(folder)/"mesh"
    src=Path(__file__).with_name("flat_mesh.cpp")
    subprocess.run([os.getenv("CXX","c++"),"-std=c++17","-O3",str(src),"-o",str(exe)],check=True)
    return str(exe)


@lru_cache(None)
def sec(L):
    return tuple(1/(A(j)/L).cos_pi()**2 for j in range(L//2))


def table(t,L):
    z=[2*(A(t*k)/(4*U)).erfcinv()**2 for k in range(1,5)]
    need(z[0]>z[1] and z[1]>z[2] and z[2]>z[3] and z[3]>0)
    rows=[[up(U*(-v*y/2).exp()) for v in z] for y in sec(L)]+[[0]*4]
    M=[]
    for v in z:
        x=(3+v+((3+v)**2-8*v).sqrt())/2
        need(x>v)
        M.append(x*(x/v-1).sqrt()*(-x/2).exp())
    return rows,M


def launch(exe,n,N,K,d):
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    proc.stdin.write(f"{n} {N} {K} {d}\n".encode())
    proc.stdin.flush()
    count,expanded=map(int,proc.stdout.readline().split())
    need(count>0 and expanded==comb(N-n*d+n-1,n-1))
    return proc,count


def grid(proc,rows):
    data="1\n"+"\n".join(" ".join(map(str,row)) for row in rows)+"\n"
    proc.stdin.write(data.encode())
    proc.stdin.flush()
    best,*p=map(int,proc.stdout.readline().split())
    need(len(p)==4)
    return best,p


def direct(rows,p,K):
    L=2*(len(rows)-1)
    total=0
    for j in range(L):
        d=sorted(min((j-i*K)%L,(i*K-j)%L) for i in p)
        total+=max(rows[h][k] for k,h in enumerate(d))
    return total


def verify(job, emit=None):
    exe,n,l,r,B,N,K=job
    d=mesh_distance(N,B)
    L=N*K
    proc,count=launch(exe,n,N,K,d)
    t=r
    score=U
    steps=0
    try:
        while t>l:
            rows,M=table(t,L)
            best,p=grid(proc,rows)
            need(best==direct(rows,p,K))
            # A bound for the smooth negative curvature in the trapezoid rule
            # and the angular interpolation bound, both in probability units.
            trap=n*A.pi()*sum(M)/(4*L*L)
            move=n*n*A.pi()*M[2]/(2*N*N)
            prob=(best+L-1)//L + up(U*(trap+move))
            room=t-prob
            if room<=10:
                raise ArithmeticError((job[1:],t,best,p,up(trap*U),up(move*U),room))
            a=max(l,t-(room*9//10))
            need(l<=a<t)
            if emit is not None:
                emit(n,a,t,B,L,best,up(U*(trap+move)))
            score=min(score,a-prob)
            steps+=1
            t=a
    finally:
        proc.stdin.write(b"0\n")
        proc.stdin.close()
        need(proc.wait()==0)
    need(score>0 and steps and t==l)
    return n,l,r,B,N,K,d,count,steps,score


def jobs(exe,n):
    a=50000
    for b,N3,N4 in [(100000,64,48),(250000,64,48),(500000,64,48),
                    (750000,64,56),(850000,80,64),(900000,88,80),
                    (940000,104,92),(960000,144,104),(970000,168,120),
                    (980000,192,144),(985000,240,168),(990000,288,192)]:
        B,=[v for x,y,v in bands if x<=a<b<=y]
        yield (exe,n,1000*a,1000*b,B,N3 if n==3 else N4,4)
        a=b
    need(a==990000)


def main():
    print("Planar rank at most two, four equal tests. Probability scale",U)
    print("n left right merge_angle_in_millionths N K minimum_gap representatives levels margin")
    with tempfile.TemporaryDirectory() as folder:
        exe=make(folder)
        tasks=list(jobs(exe,3))+list(jobs(exe,4))
        positions={3:U//20,4:U//20}
        total=0
        margin=U
        nodes=0
        with ProcessPoolExecutor(max_workers=int(os.getenv("SIME_WORKERS","6"))) as pool:
            for row in pool.map(verify,tasks):
                n,a,b,B,N,K,d,count,steps,score=row
                need(a==positions[n] and a<b)
                positions[n]=b
                total+=steps
                nodes+=count*steps
                margin=min(margin,score)
                print(*row,flush=True)
        need(positions=={3:99*U//100,4:99*U//100})
        print("Intervals",total,"grid evaluations",nodes,"minimum margin",margin)
    print("PASS")


if __name__=="__main__":
    main()
