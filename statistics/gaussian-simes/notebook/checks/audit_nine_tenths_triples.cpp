// Exact subdivision for the triple exponents. C++17, no external libraries.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=long long;
using Box=array<I,6>;
constexpr I S=200000, U=19*S/10, CAP=91*S/100, INF=20*S, GAP=S/500;
constexpr I delta=1; // 1/200000
I up(I n,I d){return (n+d-1)/d;}
I root(I n) {
    I a=sqrt(static_cast<double>(n));
    while(a*a>n) --a;
    while((a+1)*(a+1)<=n) ++a;
    return a;
}
// J(x,y,r)>=2, x<=y<=U, implies r <= (sqrt(xy)-sqrt((2-x)(2-y)))/2.
I cap(I x,I y){return up(root(x*y)+1-root((2*S-x)*(2*S-y)),2);}
I J(I x,I y,I r){
    if(x*S*S<=r*r*y) return y;
    return y+up(x*S*S+r*r*y-2*r*S*root(x*y),S*S-r*r);
}
I degree(I x,I r){return max(0LL,up(x*S*S,S*S+r*r)-S)+4*delta;}
// Only nonnegative test tilts. Lower endpoints of thresholds, upper correlations.
I tilt(I x,I y,I z,I r,I s,I t) {
    I a=x*S/(S+r+s), b=y*S/(S+r+t), c=z*S/(S+s+t);
    for(int i=0;i<4;i++){
        a=max(0LL,x-(r*b+s*c)/S);
        b=max(0LL,y-(r*a+t*c)/S);
        c=max(0LL,z-(s*a+t*b)/S);
    }
    I cost=(2*(x*a+y*b+z*c)-a*a-b*b-c*c)*S-2*(r*a*b+s*a*c+t*b*c);
    if(cost<0) return 0;
    return cost/(S*S);
}
struct Proof {
    int mask;
    I ok=0,out=0,geo=0,deep=0,least=INF;
    void check(Box lo,Box hi,I depth){
        deep=max(deep,depth);
        auto &[x,y,z,r,s,t]=lo;
        auto &[X,Y,Z,R,H,T]=hi;
        y=max(x,y); z=max(y,z); Y=min(Y,Z); X=min(X,Y);
        if(x>X||y>Y||z>Z){out++;return;}
        if(mask&1) R=min(R,cap(X,Y));
        if(mask&2) H=min(H,cap(X,Z));
        if(mask&4) T=min(T,cap(Y,Z));
        if(r>R||s>H||t>T){out++;return;}
        I j=mask&1?J(X,Y,r):INF, k=mask&2?J(X,Z,s):INF, l=mask&4?J(Y,Z,t):INF;
        if(min({j,k,l})<2*S){out++;return;}
        I fixed=min({j+min({Z-S,degree(Z,max(s,t)),k-2*S,l-2*S}),
                     k+min({Y-S,degree(Y,max(r,t)),j-2*S,l-2*S}),
                     l+min({X-S,degree(X,max(r,s)),j-2*S,k-2*S})});
        I tri=up(min(j,X+Y)+min(k,X+Z)+min(l,Y+Z),2)-S;
        if(mask==1||mask==2||mask==4) tri=INF;
        I target=min(fixed,tri);
        I common=tilt(S,S,S,R,H,T);
        I leader=(common-S)*x/S+z;
        if(common<S) leader=z; // replace by a one-coordinate tilt
        I singles=tilt(root(x*S),root(y*S),root(z*S),R,H,T);
        I gap=min(leader,singles)-target;
        if(gap>=GAP){ok++;geo+=(min(leader,singles)-fixed<GAP);least=min(least,gap);return;}
        int p=0;
        for(int i=1;i<6;i++) if(hi[i]-lo[i]>hi[p]-lo[p]) p=i;
        I mid=(lo[p]+hi[p])/2;
        if(mid<=lo[p] || depth>160){
            cerr<<"unresolved mask "<<mask<<" costs "<<singles<<' '<<leader<<" target "<<target<<'\n';
            for(int i=0;i<6;i++) cerr<<lo[i]<<','<<hi[i]<<' ';
            cerr<<'\n';exit(1);
        }
        Box h=hi;h[p]=mid;
        check(lo,h,depth+1);
        lo[p]=mid;
        check(lo,hi,depth+1);
    }
};
int main(){
    cout<<"scale "<<S<<" upper "<<U<<" cap "<<CAP<<" delta "<<delta<<" gap "<<GAP<<endl;
    I yes=0,no=0,tri=0;
    for(int mask=1;mask<=7;mask++){
        Proof p{mask};
        Box lo{S,S,S},hi{U,U,U};
        for(int i=0;i<3;i++){
            bool strong=(mask>>i)&1;
            lo[i+3]=strong?delta:0;
            hi[i+3]=strong?CAP:delta;
        }
        p.check(lo,hi,0);
        cout<<"mask "<<mask<<" accepted "<<p.ok<<" excluded "<<p.out<<" using triangle "<<p.geo
            <<" depth "<<p.deep<<" gap units "<<p.least<<endl;
        yes+=p.ok;no+=p.out;tri+=p.geo;
    }
    cout<<"totals "<<yes<<' '<<no<<' '<<tri<<endl;
}
