// Signed-permutation projection, orders four to six. GNU C++17.
// Fixed-point contractions as in block_spectrum.cpp, on the full list of tests.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
using W=__int128_t;
const I V=I(1)<<36, unit=100000000;
#define need(c) do {if (!(c)) {cerr<<"condition failed: "<<#c<<" line "<<__LINE__<<endl;exit(2);}} while (0)
struct Iv { I l,u; };
struct Sum {
    W l=0,u=0;
    void addprod(Iv a,Iv b){
        W x=W(a.l)*b.l,y=W(a.l)*b.u,z=W(a.u)*b.l,w=W(a.u)*b.u;
        l+=min(min(x,y),min(z,w));
        u+=max(max(x,y),max(z,w));
    }
    Iv round()const{
        need(l>=-W(1<<22)*V*V && l<=u && u<=W(1<<22)*V*V);
        return {I(l>>36),I((u+V-1)>>36)};
    }
};
Iv mul(Iv a,Iv b){
    Sum t;t.addprod(a,b);return t.round();
}
I down(W x,I d){
    need(d>0 && -W(1<<24)*V*d<=x && x<=W(1<<24)*V*d);
    return x>=0?I(x/d):-I((-x+d-1)/d);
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
int m,N,n,qn,qd;
vector<vector<vector<int>>> tags[4];
struct Entry {
    int i,j;
    array<I,12> c;
    Iv value;
    void eval(I l,I r,I den){
        int a=0;
        if(l>=unit/2){ a=m; I b=unit-r;r=unit-l;l=b; }
        I x=0,y=0;
        for(int t=m-1;t>=0;--t){
            I coeff=c[a+t]*V;
            x=coeff+down(W(x)*(x<0?r:l),unit);
            y=coeff-down(-W(y)*(y>0?r:l),unit);
        }
        value={down(x,den),-down(-y,den)};
        need(value.l>=-256*V && value.u<=256*V && value.l<=value.u);
    }
};
struct Kernel { int den; vector<Entry> entries; } kernels[7];
using Vec=vector<Iv>;
vector<Vec> datah;
struct Shape {
    vector<int> s;
    Vec out;
    bool done;
    const Vec &get(){
        if(done)return out;
        done=true;
        auto &table=tags[s.size()];
        for(int i=0;i<(int)table.size();++i){
            Iv t={0,0};
            for(auto &p:table[i]){
                Iv b=datah[s[0]][p[0]];
                for(int j=1;j<(int)s.size();++j)b=mul(b,datah[s[j]][p[j]]);
                t.l+=b.l;t.u+=b.u;
            }
            need(t.l>=-48*V && t.u<=48*V);
            out[i]=t;
        }
        return out;
    }
};
vector<Shape> shapes;
struct Term {
    int k,i;
    Vec out;
    bool done;
    const Vec &get(){
        if(done)return out;
        done=true;
        const Vec &a=shapes[i].get();
        Sum sums[56];
        for(const auto &e:kernels[k].entries)sums[e.j].addprod(a[e.i],e.value);
        for(size_t j=0;j<out.size();++j)out[j]=sums[j].round();
        return out;
    }
};
vector<Term> terms;
struct Moment {
    int t,j;
    Iv value;
    bool done;
    Iv get(){
        if(done)return value;
        done=true;
        const Vec &a=terms[t].get(),&b=shapes[j].get();
        Sum s;
        for(size_t k=0;k<a.size();++k)s.addprod(a[k],b[k]);
        value=s.round();
        need(value.l>=-1000*V && value.u<=1000*V);
        return value;
    }
};
vector<Moment> moments;
I mag(Iv a){return max(-a.l,a.u);}
struct Item{
    int index,direct;
    I weight;
    Iv value;
};
struct Layer{
    I b,radial;
    int pairindex;
    vector<Item> v;
    I loss(int h,I g)const{
        W s=0;
        for(const auto &t:v){
            I r=t.direct?max(I(0),g-t.value.l):max(g-t.value.l,t.value.u-g);
            I u=I((W(r)*t.weight+V-1)>>36);
            need(u>=0 && u<=100000*V);
            s+=W(u)*u;
        }
        I w=h%2?abs(g):max(I(0),-g);
        return rootup(s)+I((W(w)*radial+V-1)>>36);
    }
    pair<I,I> best(int h)const{
        if(h==3){
            need(v.size()==1);
            return {((m-2)*mag(v[0].value)+3*(m-1)-1)/(3*(m-1)),0};
        }
        if(h==5 && m==4){
            need(v.size()==2);
            Iv a=v[0].value,b=v[1].value,c=a;
            c={c.l+b.l,c.u+b.u};a={a.l-b.u,a.u-b.l};
            return {(mag(c)+8)/9+(mag(a)+3)/4,0};
        }
        I l=0,r=0;
        for(const auto &t:v){l=min(l,t.value.l);r=max(r,t.value.u);}
        pair<I,I> result={loss(h,0),0};
        // Any shift gives a valid lower bound. Optimize only among tested shifts.
        for(int i=0;i<8 && r-l>2;++i){
            I x=l+(r-l)/3,y=r-(r-l)/3;
            I u=loss(h,x),w=loss(h,y);
            result=min(result,min(make_pair(u,x),make_pair(w,y)));
            if(u<=w)r=y;else l=x;
        }
        return result;
    }
};
vector<Layer> layers;
void read_header(){
    need((W(-3)>>1)==-2);
    cin>>m>>N>>qn>>qd;
    need((m==4 || m==5 || m==6) && N>=6 && N<=120 && N%2==0 && qn>0 && qn<qd && qd<=10000);
    for(int d=1;d<=3;++d){
        int a;cin>>a;need(a>=1 && a<=56);
        tags[d].resize(a);
        for(auto &list:tags[d]){
            int b;cin>>b;need(b>=1 && b<=6);
            list.resize(b,vector<int>(d));
            for(auto &p:list)for(int &x:p){cin>>x;need(x>=0 && x<m);}
        }
    }
    for(int k=2;k<=m;++k){
        auto &a=kernels[k];
        int nb;cin>>a.den>>nb;
        need(a.den>0 && nb>=0 && nb<=56*56);
        a.entries.resize(nb);
        for(auto &e:a.entries){
            cin>>e.i>>e.j;
            need(e.i>=0 && e.i<(int)tags[k/2].size() && e.j>=0 && e.j<(int)tags[k-k/2].size());
            for(int j=0;j<2*m;++j){ cin>>e.c[j];need(-1000000<=e.c[j] && e.c[j]<=1000000); }
        }
    }
    int a;cin>>a;shapes.resize(a);
    for(auto &s:shapes){
        int d;cin>>d;need(d>0 && d<=3);
        s.s.resize(d);s.out.resize(tags[d].size());
        for(int &x:s.s){cin>>x;need(x>0 && x<=N);}
    }
    cin>>a;terms.resize(a);
    for(auto &t:terms){
        cin>>t.k>>t.i;
        need(t.k>=2 && t.k<=m && (int)shapes.at(t.i).s.size()==t.k/2);
        t.out.resize(tags[t.k-t.k/2].size());
    }
    cin>>a;moments.resize(a);
    for(auto &u:moments){
        cin>>u.t>>u.j;
        need(terms.at(u.t).out.size()==shapes.at(u.j).out.size());
    }
    layers.resize(N+1);
    for(int h=2;h<=N;++h){
        auto &v=layers[h];int count;
        cin>>v.pairindex>>v.b>>v.radial>>count;
        need(count>=0 && count<=50000 && v.b>=0 && v.b<=V && v.radial>0 && v.radial<=1000*V);
        need(h%2 || (v.pairindex>=0 && v.pairindex<(int)moments.size()));
        v.v.resize(count);
        for(auto &t:v.v){
            cin>>t.index>>t.weight>>t.direct;
            need(t.index>=0 && t.index<(int)moments.size() && t.weight>0 && t.weight<=128*V);
            need(t.direct==0 || t.direct==1);
        }
    }
    need(cin.good());
    datah.resize(N+1,Vec(m));
    cout<<"ready"<<endl;
}
void run(I l,I r,I tail){
    need(0<l && l<r && r<=unit && n>=6 && n%2==0 && n<=N && tail>=0 && tail<(1<<20)*V);
    for(int i=1;i<=N;i++)for(auto &u:datah[i]){
        if(i<=n/2)cin>>u.l>>u.u;else u={0,0};
        need(u.l>=-2*V && u.u<=2*V && u.l<=u.u);
    }
    need(cin.good());
    for(int k=2;k<=m;k++)for(auto &e:kernels[k].entries)e.eval(l,r,kernels[k].den);
    for(auto &a:shapes)a.done=false;
    for(auto &a:terms)a.done=false;
    for(auto &a:moments)a.done=false;
    I power=V,penalty=0,minimum=V;
    vector<I> c(n/2+1);
    for(int h=2;h<=n;++h){
        auto &t=layers[h];
        if(h%2==0){
            Iv x=moments[t.pairindex].get();
            c[h/2]=mul(x,{t.b,t.b+1}).l;
        }
        if(h>=3){
            for(auto &z:t.v)z.value=moments[z.index].get();
            auto [value,g]=t.best(h);
            I loss=I((W(value)*power+V-1)>>36);
            need(value>=0 && loss<=100000*V);
            penalty+=loss;
#ifdef AUDIT
            cout<<h<<" "<<value<<" "<<g;
            for(auto &z:t.v)cout<<" "<<z.value.l<<" "<<z.value.u;
            cout<<'\n';
#endif
        }
        power=(power*qn+qd-1)/qd;
    }
    constexpr int pieces=96;
    for(int i=0;i<pieces;++i){
        I w=0;
        for(int h=n/2;h>=1;--h)
            w=c[h]+down(W(w)*(w<0?i+1:i)*qn*qn,I(pieces)*qd*qd);
        minimum=min(minimum,w);
    }
    cout<<minimum-penalty-tail<<" "<<minimum<<" "<<penalty<<endl;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    read_header();
    I l,r,tail;
    while(cin>>l>>r>>n>>tail)run(l,r,tail);
    return 0;
}
