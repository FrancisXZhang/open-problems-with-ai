// Mixed angles for two Gaussian pairs. GNU C++17.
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
R readrow(){
    R x;
    for(auto &a:x){
        cin>>a.l>>a.u;
        need(cin && -V<=a.l && a.l<=a.u && a.u<=V);
    }
    return x;
}

constexpr I S=I(1)<<32;
Iv dot(const T &x,const T &y){
    Iv z{};
    for(int k=0;k<10;++k){
        Iv a=prod(x[k],y[k]);
        z.l+=a.l;z.u+=a.u;
    }
    return z;
}
Iv scaled(Iv a,Iv power){
    W l=W(a.l)*(a.l<0 ? power.u:power.l);
    W u=W(a.u)*(a.u<0 ? power.l:power.u);
    return {I(l>>62),I((u+((W(1)<<62)-1))>>62)};
}
I rootup(W x){
    need(x>=0 && x<(W(1)<<124));
    I a=0,b=I(1)<<62;
    while(b-a>1){
        I m=(a+b)/2;
        if(W(m)*m>x)b=m;else a=m;
    }
    return b;
}
Iv combined(Iv a,Iv b,int mult){
    W x=W(a.l)*b.l,y=W(a.l)*b.u,z=W(a.u)*b.l,w=W(a.u)*b.u;
    return {I(mult*min(min(x,y),min(z,w))>>32),
            I((mult*max(max(x,y),max(z,w))+S-1)>>32)};
}
struct Layer{
    Iv power;
    vector<I> mag;
    vector<vector<Iv>> d,quad;
    void init(int h,int limit){
        int m=h/2+1;
        if(h>limit){
            mag.resize(m);
            for(I &x:mag){cin>>x;need(cin && 0<=x && x<=2*S);}
            return;
        }
        d.resize(m);
        vector<vector<Iv>> X(h+1,vector<Iv>(m));
        for(int l=0;l<m;++l){
            I mass=0;
            d[l].resize(m);
            for(int i=0;i<m;++i){
                auto &a=d[l][i];auto &b=X[i][l];
                cin>>a.l>>a.u>>b.l>>b.u;
                need(cin && -2*S<=a.l && a.l<=a.u && a.u<=2*S);
                need(-2*S<=b.l && b.l<=b.u && b.u<=2*S);
                X[h-i][l]=b;
                mass+=max(-a.l,a.u);
            }
            need(mass<2*S);
        }
        quad.resize(h+1);
        for(int i=0;i<=h;++i){
            auto &row=quad[i];
            row.reserve(m*(m+1)/2);
            for(int l=0;l<m;++l)for(int k=l;k<m;++k)
                row.push_back(combined(X[i][l],X[i][k],k==l?1:2));
        }
    }
    void first(int h,const vector<T> &box,vector<array<I,2>> &acc) const {
        int m=box.size();
        vector<T> a(m);
        for(int l=0;l<m;++l){
            for(int i=0;i<m;++i)for(int k=0;k<10;++k){
                auto p=prod(d[l][i],box[i][k]);
                a[l][k].l+=p.l;a[l][k].u+=p.u;
            }
            for(auto &z:a[l]){
                z.l>>=32;z.u=(z.u+S-1)>>32;
                need(-3*V<=z.l && z.l<=z.u && z.u<=3*V);
            }
        }
        vector<I> main;
        I change=0;
        for(int l=0;l<m;++l){
            T b=contract(a[l]);
            for(int k=l;k<m;++k){
                Iv p=scaled(dot(b,a[k]),power);
                if(l==0 && k==0)main.push_back(p.l);
                else if(l==0 && k==1){change=-p.u;main.push_back(p.l);}
                else main.push_back(min(p.l,-p.u));
            }
        }
        for(int i=0;i<=h;++i){
            const auto &row=quad[i];
            W z=0;
            for(int k=0;k<int(main.size());++k)if(k!=1){
                I x=main[k];
                z+=W(x)*(x<0 ? row[k].u : row[k].l);
            }
            for(int t=0;t<2;++t){
                W v=z;
                if(m>1){
                    I x=t ? change:main[1];
                    v+=W(x)*(x<0 ? row[1].u:row[1].l);
                }
                acc[i][t]+=I(v>>32);
                need(-10*P<=acc[i][t] && acc[i][t]<=10*P);
            }
        }
    }
    I later(const vector<T> &box) const {
        W total=0;
        for(int i=0;i<int(box.size());++i){
            auto c=contract(box[i]);
            for(int j=i;j<int(box.size());++j){
                Iv x=dot(c,box[j]);
                W u=(W(max(-x.l,x.u))*mag[i]*mag[j]+((W(1)<<76)-1))>>76;
                total+=(i==j?1:2)*u*u;
            }
        }
        return I((W(rootup(6*total))*power.u+U-1)>>50);
    }
};
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    need((I(-3)>>1)==-2 && (W(-3)>>1)==-2);
    setup();
    int n,limit,num,den;
    cin>>n>>limit>>num>>den;
    need(cin && 2<=limit && limit<=n && limit<=120 && n<=500 && 0<num && num<den && den<=100000);
    vector<Layer> layer(n+1);
    Iv power{U,U};
    for(int h=1;h<=n;++h){
        layer[h].power=power;
        layer[h].init(h,limit);
        power={I(W(power.l)*num/den),I((W(power.u)*num+den-1)/den)};
    }
    cout<<"ready"<<endl;
    I tail;
    while(cin>>tail){
        need(0<=tail && tail<P);
        vector<R> v(n+1);
        for(auto &r:v)r=readrow();
        vector<array<I,2>> acc(limit+1);
        I minimum=P,last=0,penalty=0;
        int passed=0;
        for(int h=1;h<=n;++h){
            vector<T> box;
            for(int i=0;i<=h/2;++i)box.push_back(pairbox(v[i],v[h-i]));
            if(h<=limit){
                layer[h].first(h,box,acc);
                I gap=P;
                for(int t=0;t<2;++t){
                    I prefix=0;
                    for(int i=0;i<=h;++i){
                        prefix+=acc[i][t];
                        gap=min(gap,prefix);
                    }
                }
                minimum=min(minimum,gap);
                last=gap;
            }else{
                penalty+=layer[h].later(box);
                if(last<=penalty)break;
            }
            if(minimum<=0)break;
            passed=h;
        }
        cout<<passed<<" "<<min(minimum,last-penalty-tail)<<" "<<last<<" "<<penalty<<endl;
    }
}
