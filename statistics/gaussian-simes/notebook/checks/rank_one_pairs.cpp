// Four equal tests, two independent pairs, rank-one cross-covariance.
// Read four interval integrals per degree. GNU C++17.
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr I V=I(1)<<26, U=I(1)<<50, P=I(1)<<40;
#define verify(c) do { if(!(c)){cerr<<"failed at "<<__LINE__<<endl;exit(2);} }while(0)
struct Interval {I a,b;};
using F=array<Interval,4>;
using Row=array<Interval,16>;
Interval multiply(Interval x,Interval y){
    I a=x.a*y.a, b=x.a*y.b, c=x.b*y.a, d=x.b*y.b;
    return {min(min(a,b),min(c,d)),max(max(a,b),max(c,d))};
}
int index4(int a,int b,int c,int d){
    return ((4*a+b)*4+c)*4+d;
}
int main(){
    int Q[256]={};
    for(int a=0;a<4;++a)for(int b=0;b<4;++b)
    for(int c=0;c<4;++c)for(int d=0;d<4;++d){
        int v[4]={a,b,c,d};
        sort(v,v+4);
        if(v[0]>0 || v[1]>1 || v[2]>2) continue;
        for(int i=0;i<=min(1,a);++i)for(int j=0;j<=min(1,b);++j)
        for(int k=0;k<=min(1,c);++k)for(int l=0;l<=min(1,d);++l)
            Q[index4(a-i,b-j,c-k,d-l)]+=((i+j+k+l)%2==0?1:-1);
    }
    int count=0;
    for(int x:Q){verify(abs(x)<=1);count+=abs(x);}
    verify(count==75 && (I(-1)>>1)==-1 && (W(-1)>>1)==-1);
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int n,num,den;
    while(cin>>n>>num>>den){
        verify(2<=n && n<=1200 && 1<=num && num<den && den<=100000);
        vector<F> v(n+1);
        for(auto &r:v)for(auto &x:r){cin>>x.a>>x.b;verify(cin && -V<=x.a && x.a<=x.b && x.b<=V);}
        I tail;cin>>tail;verify(cin && 0<=tail && tail<P);
        int d=n/2+1;
        vector<I> last(d*d),next(d*d);
        vector<Row> B(d),T(d);
        I low=P,final_min=0;
        int done=0;
        Interval weight{U/2,U/2};
        for(int h=1;h<=n;++h){
            for(int i=0;i<=h/2;++i){
                for(int j=0;j<16;++j){
                    Interval z=multiply(v[i][j/4],v[h-i][j%4]);
                    B[i][j]={z.a>>26,(z.b+V-1)>>26};
                }
                for(int j=0;j<16;++j){
                    Interval t{0,0};
                    for(int k=0;k<16;++k){
                        Interval y=B[i][k];
                        if(Q[16*j+k]==1){t.a+=y.a;t.b+=y.b;}
                        if(Q[16*j+k]==-1){t.a-=y.b;t.b-=y.a;}
                    }
                    T[i][j]=t;
                }
            }
            auto get=[&](int i,int j){
                if(i<0 || j<0)return I(0);
                i=min(i,h-1-i);j=min(j,h-1-j);
                return last[d*min(i,j)+max(i,j)];
            };
            I gap=P;
            for(int i=0;i<=h/2;++i)for(int j=i;j<=h/2;++j){
                I sum=0;
                for(int t=0;t<16;++t) sum+=multiply(B[i][t],T[j][t]).a;
                I extra=(W(sum)*(sum<0?weight.b:weight.a))>>62;
                I raised=i*j*get(i-1,j-1)+i*(h-j)*get(i-1,j)
                         +(h-i)*j*get(i,j-1)+(h-i)*(h-j)*get(i,j);
                I value=extra+I(raised/(h*h));
                verify(value<=4*P);
                next[i*d+j]=value;
                gap=min(gap,value);
            }
            if(h==n)final_min=gap;
            if(gap<=0 || (h==n && gap<=tail))break;
            done=h;
            low=min(low,h==n?gap-tail:gap);
            swap(last,next);
            I D=I(2*h+2)*den;
            weight={I(W(weight.a)*(2*h+1)*num/D),I((W(weight.b)*(2*h+1)*num+D-1)/D)};
        }
        cout<<done<<" "<<low<<" "<<final_min<<endl;
    }
}
