// Certificate for the three original equal masses. GNU C++17, integer arithmetic.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using I = int64_t;
using Wide = __int128_t;
constexpr I Q=1<<17, N=1<<14, step=Q/N, S=I(1)<<49, L=1<<21;
constexpr int endpt=6*N;
static I blo[endpt+1],bhi[endpt+1];
static I qo[Q+1],qi[Q+1];
#define need(cond) do { if(!(cond)) { std::cerr << "failed: " << #cond << " at " << __LINE__ << std::endl; std::exit(2); } } while(0)
I up(I n,I d) { return (n+d-1)/d; }
I plus(I a, I b) { return up(a*b,Q); }
I times(I a, I b) { return (a*b)/Q; }
I sqrlo(I w){
    if(w<=0) return 0;
    I x=0;
    for(I b=Q;b>0;b/=2) if((x+b)*(x+b)<=w)x+=b;
    return x;
}
I sqrhi(I w){ I x=sqrlo(w); return x+(x*x<w); }
void tables(){
    const I den=2*N*N*L;
    Wide sumlo=0, sumhi=0;
    for(I i=1;i<=endpt;++i) {
        I w=i*i;
        I lo=Wide(S)*(den-w)/den;
        I hi=(Wide(S)*den+den+w-1)/(den+w);
        for(I j=L;j>1;j/=2) {
            lo=Wide(lo)*lo/S;
            hi=(Wide(hi)*hi+S-1)/S;
        }
        need(0<=lo && lo<=hi && hi<=S);
        sumlo+=lo;
        sumhi+=hi;
        const Wide div=Wide(S)*N*100000000;
        blo[i]=Wide(sumlo)*79788456*Q/div;
        bhi[i]=std::min<I>(Q,(Wide(sumhi+S-hi)*79788457*Q+div-1)/div);
        // For the upper sum use the left endpoint at zero and omit the last one.
        need(blo[i-1]<=blo[i] && blo[i]<=bhi[i] && bhi[i-1]<=bhi[i]);
    }
    for(I i=0;i<=Q;++i) {
        // G^{-1}(i/Q), lower from a CDF upper bound, upper from a lower bound.
        qi[i]=(std::upper_bound(bhi,bhi+endpt+1,Q-i)-bhi-1)*step;
        qo[i]=(std::lower_bound(blo,blo+endpt+1,Q-i)-blo)*step;
        need(0<=qi[i] && qi[i]<=qo[i]);
    }
    need(qo[Q/12]<=6*Q);
}
// B=2*Phi-1 on the entire real line. Arguments n and s are in units 1/Q.
I central(I n,I s){
    if(n<=0)return 0;
    if(!s)return Q;
    return blo[std::min<I>(endpt,(n*N)/s)];
}
I outer(I n,I s){
    if(n<=0)return 0;
    if(!s || n>=6*s)return Q;
    return bhi[up(n*N,s)];
}
struct Range { I l,h; };
struct Noise {
    I umin,vmax,smax,tl,th,limit,delta;
    // Bound the odd central CDF of uX+tau W given |X|<a.
    I cdf(I t) const {
        if(t<0){
            I cost=outer(-t,tl);
            if(delta>0 && umin>0)
                cost=std::min(cost,up(Q*outer(-t,umin),delta));
            return -cost;
        }
        if(t==0)return 0;
        I base=central(t,smax);
        I second= t>=limit ? central(t-limit,th) : -outer(limit-t,tl);
        return std::max(base,(central(t+limit,th)+second)/2);
    }
    I accept(I y,I q) const {
        const I z=plus(vmax,y);
        if(tl==0 && umin==0 && z>=q)return 0;
        return std::max<I>(0,(cdf(q+z)+cdf(q-z))/2);
    }
};
static I passed[24],outside,seen,smallest=Q;
static constexpr I maxdepth=16;
bool certify(Range T, Range d, Range u, Range v, int depth){
    ++seen;
    if(u.l>v.h || u.l*u.l+v.l*v.l>Q*Q){++outside;return true;}
    u.h=std::min(u.h,v.h);
    v.l=std::max(v.l,u.l);
    u.h=std::min(u.h,sqrhi(Q*Q-v.l*v.l));
    v.h=std::min(v.h,sqrhi(Q*Q-u.l*u.l));
    // Target (27/25)*2*d^2/(1+d^2)^2 at the upper endpoint.
    const Wide den=Wide(Q)*Q+Wide(d.h)*d.h;
    const I target=(Wide(54)*Q*Q*Q*d.h*d.h+25*den*den-1)/(25*den*den);
    I delta=Q-T.h;
    I a=qo[T.l], b=qi[up(2*T.h,3)], c=qi[up(T.h,3)];
    I q1=times(d.l,c), q2=times(d.l,b);
    I tl=sqrlo(Q*Q-u.h*u.h-v.h*v.h),th=sqrhi(Q*Q-u.l*u.l-v.l*v.l);
    Noise left{u.l,v.h,sqrhi(Q*Q-v.l*v.l),tl,th,plus(a,u.h),delta};
    Noise right{v.l,u.h,sqrhi(Q*Q-u.l*u.l),tl,th,plus(a,v.h),delta};
    I n=(depth<3 ? 8 : (depth<5 ? 16 : 32));
    I total=0;
    for(I i=1; i<=n;++i){
        I y1=qo[(3*n-i)*T.l/(3*n)];
        I y2=qo[(2*n-i)*T.l/(3*n)];
        total+=left.accept(y1,q1)+right.accept(y1,q1)
              +left.accept(y2,q2)+right.accept(y2,q2);
    }
    I lower=times(delta,central(q1,Q))+T.l*total/(3*n*Q);
    if(lower>target){
        ++passed[depth];smallest=std::min(smallest,lower-target);
        return true;
    }
    if(depth>=maxdepth || d.h-d.l<=1 || T.h-T.l<=1){
        std::cout<<"failure at T,d,u,v (units 1/"<<Q<<")\n";
        for(Range x : {T,d,u,v})std::cout<<x.l<<" "<<x.h<<"\n";
        std::cout<<"lower "<<lower<<" target "<<target<<" boxes "<<seen<<std::endl;
        return false;
    }
    auto part=[](Range x,int way){I m=(x.l+x.h)/2;return way?Range{m,x.h}:Range{x.l,m};};
    int nu=(u.h-u.l>1)?2:1, nv=(v.h-v.l>1)?2:1;
    for(int i=0;i<2;++i)for(int j=0;j<2;++j)
    for(int k=0;k<nu;++k)for(int l=0;l<nv;++l)
        if(!certify(part(T,i),part(d,j),nu==2?part(u,k):u,nv==2?part(v,l):v,depth+1))return false;
    return true;
}
int main(){
    tables();
    std::cout<<"integer scale "<<Q<<" CDF mesh denominator "<<N<<std::endl;
    for(I i=2;i<8;++i){
        for(I j=0;j<8;++j){
            Range D{std::max(Q/10,j*Q/8),(j+1)*Q/8};
            for(I m=0;m<4;m++)for(I k=m;k<4;k++){
                if(!certify({i*Q/8,(i+1)*Q/8},D,{m*Q/4,(m+1)*Q/4},{k*Q/4,(k+1)*Q/4},0))return 1;
            }
        }
        std::cout<<"T up to "<<i+1<<"/8, visited "<<seen<<std::endl;
    }
    for(int i=0;i<=maxdepth;i++)if(passed[i])std::cout<<"depth "<<i<<" passed "<<passed[i]<<"\n";
    std::cout<<"outside "<<outside<<" minimum scaled gap "<<smallest<<"\nOK\n";
}
