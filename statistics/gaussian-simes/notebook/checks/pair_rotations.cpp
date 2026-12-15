// Two equal singular values, Fourier decomposition of even Hermite degrees.
// GNU C++17. The input weights are computed by check_pair_rotations.py.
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

    constexpr I S=I(1)<<32;
    int n,num,den;
    cin>>n>>num>>den;
    need(cin && 2<=n && n<=500 && 0<num && num<den && den<=100000);
    vector<vector<vector<Iv>>> weights(n+1);
    vector<Iv> power(n+1);
    power[1]={U,U};
    for(int h=1;h<=n;++h){
        if(h>1)power[h]={I(W(power[h-1].l)*num/den),I((W(power[h-1].u)*num+den-1)/den)};
        int m=h/2+1;
        weights[h].resize(m);
        for(auto &row:weights[h]){
            row.resize(m);
            I mass=0;
            for(auto &a:row){
                cin>>a.l>>a.u;
                need(cin && -2*S<=a.l && a.l<=a.u && a.u<=2*S);
                mass+=max(abs(a.l),abs(a.u));
            }
            need(mass<2*S);
        }
    }
    cout<<"ready"<<endl;
    I tail;
    while(cin>>tail){
        need(0<=tail && tail<P);
        vector<R> v(n+1);
        for(auto &r:v)r=readrow();
        vector<Iv> partial(n/2+1);
        I minimum=P,end=0;
        int layer=0;
        for(int h=1;h<=n;++h){
            int m=h/2+1;
            vector<T> box(m);
            for(int i=0;i<m;++i)box[i]=pairbox(v[i],v[h-i]);
            for(int l=0;l<m;++l){
                T a{};
                for(int i=0;i<m;++i){
                    const auto w=weights[h][l][i];
                    for(int k=0;k<10;++k){
                        Iv z=prod(w,box[i][k]);
                        a[k].l+=z.l;a[k].u+=z.u;
                    }
                }
                for(auto &p:a){
                    p.l>>=32;p.u=(p.u+S-1)>>32;
                    need(-3*V<=p.l && p.u<=3*V);
                }
                T b=contract(a);
                I lo=0,hi=0;
                for(int k=0;k<10;++k){
                    Iv p=prod(a[k],b[k]);
                    lo+=p.l;hi+=p.u;
                }
                Iv w=power[h];
                partial[l].l+=I((W(lo)*(lo>=0?w.l:w.u))>>62);
                partial[l].u+=I((W(hi)*(hi>=0?w.u:w.l)+((W(1)<<62)-1))>>62);
                need(-2*P<=partial[l].l && partial[l].l<=partial[l].u && partial[l].u<=2*P);
            }
            I step=partial[0].l;
            for(int l=1;l<m;++l)step-=max(-partial[l].l,partial[l].u);
            if(h==n)step-=tail;
            minimum=min(minimum,step);
            if(step<=0)break;
            end=step;
            layer=h;
        }
        cout<<layer<<" "<<minimum<<" "<<end<<endl;
    }
}
