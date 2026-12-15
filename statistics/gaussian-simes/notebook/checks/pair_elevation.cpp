// Four equal tests, two independent pairs, rank-one cross-covariance.
// Read four interval integrals per degree. GNU C++17.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr I V=I(1)<<26, P=I(1)<<40, U=I(1)<<50;
#define need(c) do {if (!(c)) {cerr<<"condition failed: "<<#c<<" line "<<__LINE__<<endl;exit(2);}} while (0)
struct Iv { I l,u; };
using R=array<Iv,4>;
using T=array<Iv,10>;
int lookup[4][4],Q[10][10];
int gamma4(int a,int b,int c,int d){
    // Difference tensor, indexed by cumulative central probabilities.
    int coef=0;
    for(int mask=0;mask<16;mask++){
        int v[4]={a,b,c,d},sign=1;
        for(int j=0;j<4;++j) if(mask>>j&1){ ++v[j];sign=-sign; }
        sort(v,v+4);
        if(v[0]==0 && v[1]<=1 && v[2]<=2 && v[3]<=3)coef+=sign;
    }
    return coef;
}
void setup(){
    int index=0,count=0;
    for(int i=0;i<4;i++)for(int j=0;j<=i;j++)lookup[i][j]=lookup[j][i]=index++;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)
    for(int k=0;k<4;k++)for(int l=0;l<4;l++){
        int t=gamma4(i,j,k,l);
        need(abs(t)<=1);
        count+=abs(t);Q[lookup[i][j]][lookup[k][l]]=t;
    }
    need(index==10 && count==75);
}
Iv prod(Iv a,Iv b){
    I x=a.l*b.l,y=a.l*b.u,z=a.u*b.l,w=a.u*b.u;
    return {min(min(x,y),min(z,w)),max(max(x,y),max(z,w))};
}
T pairbox(const R &a,const R &b){
    T t;
    for(int i=0;i<4;i++)for(int j=0;j<=i;j++){
        Iv x=prod(a[i],b[j]);
        if(i!=j){Iv y=prod(a[j],b[i]);x.l+=y.l;x.u+=y.u;}
        // Signed right shifts are checked at startup.
        t[lookup[i][j]]={x.l>>26,(x.u+V-1)>>26};
    }
    return t;
}
T contract(const T &x){
    T t{};
    for(int i=0;i<10;i++)for(int j=0;j<10;j++){
        if(Q[i][j]>0){t[i].l+=x[j].l;t[i].u+=x[j].u;}
        if(Q[i][j]<0){t[i].l-=x[j].u;t[i].u-=x[j].l;}
    }
    return t;
}
I lower(const T &x,const T &y){
    I z=0;
    for(int j=0;j<10;j++)z+=prod(x[j],y[j]).l;
    return z;
}
R readrow(){
    R x;
    for(auto &a:x){
        cin>>a.l>>a.u;
        need(cin && -V<=a.l && a.l<=a.u && a.u<=V);
    }
    return x;
}
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    need((I(-3)>>1)==-2 && (W(-3)>>1)==-2);
    setup();
    int n,num,den;
    while(cin>>n>>num>>den){
        need(8<=n && n<=1200 && 1<=num && num<den && den<=100000);
        vector<R> v(n+1);
        for(auto &r:v)r=readrow();
        I tail;cin>>tail;
        need(cin && 0<=tail && tail<P);

        int d=n/2+1;
        vector<I> last(d*d),next(d*d);
        vector<T> small(d*d),big((n+1)*(n+2)/2);
        for(int j=0;j<d;++j)for(int i=0;i<=j;++i)
            small[i*d+j]=contract(pairbox(v[i],v[j]));
        for(int i=1;i<=n;++i)for(int j=(i+1)/2;j<=i;++j)
            big[i*(i+1)/2+j]=pairbox(v[i],v[j]);
        I low=P,final_min=0;
        int done=0;
        Iv weight{U/2,U/2};
        for(int h=1;h<=n;++h){
            auto get=[&](int i,int j){
                if(i<0 || j<0)return I(0);
                i=min(i,h-1-i);j=min(j,h-1-j);
                return last[d*min(i,j)+max(i,j)];
            };
            I gap=P;
            for(int i=0;i<=h/2;++i)for(int j=i;j<=h/2;++j){
                int x=h-i;
                I sum=lower(big[x*(x+1)/2+h-j],small[i*d+j]);
                I extra=(W(sum)*(sum<0?weight.u:weight.l))>>62;
                I raised=i*j*get(i-1,j-1)+i*(h-j)*get(i-1,j)
                         +(h-i)*j*get(i,j-1)+(h-i)*(h-j)*get(i,j);
                I value=extra+I(raised/(h*h));
                need(value<=4*P);
                next[i*d+j]=value;
                gap=min(gap,value);
            }
            if(h==n)final_min=gap;
            if(gap<=0 || (h==n && gap<=tail))break;
            done=h;
            low=min(low,h==n?gap-tail:gap);
            swap(last,next);
            I D=I(2*h+2)*den;
            weight={I(W(weight.l)*(2*h+1)*num/D),I((W(weight.u)*(2*h+1)*num+D-1)/D)};
        }
        cout<<done<<" "<<low<<" "<<final_min<<endl;
    }
}
