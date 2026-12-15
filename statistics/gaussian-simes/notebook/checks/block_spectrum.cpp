// Two internally independent groups, orders 5 and 6. GNU C++17.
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
        return value=s.round();
    }
};
vector<Moment> moments;
struct Record { int index; I weight; int flag; };
struct Degree {
    int id;
    I b;
    int rank[4];
    vector<Record> items[4];
};
vector<Degree> degrees;
void read_header(){
    need((W(-3)>>1)==-2);
    cin>>m>>N>>qn>>qd;
    need((m==5 || m==6) && N>0 && N<=64 && qn>0 && qn<qd && qd<=10000);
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
    degrees.resize(N+1);
    for(int h=1;h<=N;++h){
        auto &v=degrees[h];cin>>v.id>>v.b;
        need(v.b>=0 && v.b<=V && v.id>=0 && v.id<(int)moments.size());
        for(int d=1;d<=m/2;++d){
            int count;cin>>v.rank[d]>>count;
            need(v.rank[d]>0 && v.rank[d]<=512 && count>=0 && count<=200000);
            v.items[d].resize(count);
            for(auto &e:v.items[d]){
                cin>>e.index>>e.weight>>e.flag;
                need(e.index>=0 && e.index<(int)moments.size() && e.weight>0 && e.weight<=8*V);
                need(e.flag==0 || e.flag==1);
            }
        }
    }
    need(cin.good());
    datah.resize(N+1,Vec(m));
    cout<<"ready"<<endl;
}
void run(I l,I r,I tail){
    need(0<l && l<r && r<=unit && n>=1 && n<=N && tail>=0 && tail<(1<<20)*V);
    for(int i=1;i<=N;i++)for(auto &u:datah[i]){
        if(i<=n)cin>>u.l>>u.u;else u={0,0};
        need(u.l>=-2*V && u.u<=2*V && u.l<=u.u);
    }
    need(cin.good());
    for(int k=2;k<=m;k++)for(auto &e:kernels[k].entries)e.eval(l,r,kernels[k].den);
    for(auto &a:shapes)a.done=false;
    for(auto &a:terms)a.done=false;
    for(auto &a:moments)a.done=false;
    I power=V,penalty[4]={},c[65];
    for(int h=1;h<=n;h++){
        auto &v=degrees[h];
        c[h]=mul(moments[v.id].get(),{v.b,v.b+1}).l;
        for(int d=1;d<=m/2;++d){
            W sum=0;
            for(auto &e:v.items[d]){
                Iv b=moments[e.index].get();
                I mag=max(-b.l,e.flag?I(0):b.u);
                I u=I((W(mag)*e.weight+V-1)>>36);
                need(0<=u && u<=1000*V);
                sum+=W(u)*u;
            }
            I z=rootup(v.rank[d]*sum);
            I t=I((W(power)*z+V-1)>>36);
            need(t>=0 && t<=10000*V);
            penalty[d]+=t;
        }
        power=(power*qn+qd-1)/qd;
    }
    I minimum=V;
    constexpr int parts=64;
    for(int i=0;i<parts;++i){
        I v=0;
        for(int h=n;h>=1;--h)
            v=c[h]+down(W(v)*(v<0?i+1:i)*qn,parts*qd);
        minimum=min(minimum,v);
    }
    I loss=*max_element(penalty+1,penalty+1+m/2);
    cout<<minimum-loss-tail<<" "<<minimum<<" "<<loss<<endl;
#ifdef AUDIT
    for(auto &u:moments){
        need(u.done);
        cout<<u.value.l<<" "<<u.value.u<<" ";
    }
    for(int d=1;d<=m/2;d++)cout<<penalty[d]<<" ";
    cout<<endl;
#endif
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    read_header();
    I l,r,tail;
    while(cin>>l>>r>>n>>tail)run(l,r,tail);
    return 0;
}
