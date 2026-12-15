// Planar Gaussian tests. Exact integer evaluation of the circular trapezoid sums.
// Threshold values rounded upward by check_flat_mesh.py.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
using Quad=array<int,4>;
#define need(e) do{if(!(e)){cerr<<"check failed line "<<__LINE__<<endl;exit(2);}}while(false)
struct Mesh{
    int n,N,K,L,d;
    vector<Quad> points;
    vector<int> dist;
    I total=0;
    void generate(){
        need(n==3 || n==4);
        need(N>=8 && N<=1024 && K>=2 && K<=16 && K%2==0);
        L=N*K;
        need(d>0 && n*d<=N);
        if(n==3){
            for(int a=d;a<=N-2*d;++a)
                for(int b=d;b<=N-a-d;++b){
                    int c=N-a-b;
                    if(a>c) continue;
                    total+=(a==c?1:2);
                    points.push_back({0,0,K*a,K*(a+b)});
                }
        }else{
            for(int a=d;a<=N/4;++a)
                for(int b=a;b<=N-3*a;++b)
                    for(int c=a;c<=N-a-2*b;++c){
                        Quad z={a,b,c,N-a-b-c};
                        need(z[3]>=b);
                        int stab=0;
                        bool keep=true;
                        for(int i=0;i<4;++i)for(int h:{1,3}){
                            Quad q;
                            for(int j=0;j<4;++j)q[j]=z[(i+h*j)%4];
                            if(q<z)keep=false;
                            if(q==z)++stab;
                        }
                        if(!keep)continue;
                        need(stab>=1 && 8%stab==0);
                        total+=8/stab;
                        points.push_back({0,K*a,K*(a+b),K*(a+b+c)});
                    }
        }
        int v=N-n*d;
        I count=I(v+1)*(v+2)/2;
        if(n==4)count=count*(v+3)/3;
        need(total==count && !points.empty());
        dist.resize(2*L);
        for(int j=0;j<2*L;++j)dist[j]=min(j%L,L-j%L);
    }
    I value(const Quad& p,const vector<Quad>& g)const{
        I sum=0;
        for(int j=0;j<L;++j){
            int a=dist[j+p[0]],b=dist[j+p[1]],c=dist[j+p[2]],d=dist[j+p[3]];
            int u=min(a,b),v=max(a,b),w=min(c,d),x=max(c,d);
            int f=max(u,w),h=min(v,x);
            sum+=max(max(g[min(u,w)][0],g[min(f,h)][1]),
                     max(g[max(f,h)][2],g[max(v,x)][3]));
        }
        return sum;
    }
    void work(){
        generate();
        cout<<points.size()<<" "<<total<<endl;
        vector<Quad> g(L/2+1);
        int cmd=0;
        while(cin>>cmd && cmd==1){
            for(auto &row:g)for(int& y:row)need((cin>>y) && 0<=y && y<=1000000000);
            I hi=-1;
            Quad best={0,0,0,0};
            for(const auto& p:points){
                I s=value(p,g);
                if(s>hi){hi=s;best=p;}
            }
            need(0<=hi && hi<=I(L)*1000000000);
            cout<<hi;
            for(int x:best)cout<<" "<<x/K;
            cout<<endl;
        }
        need(cmd==0);
    }
};
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Mesh m;
    need(cin>>m.n>>m.N>>m.K>>m.d);
    m.work();
}
