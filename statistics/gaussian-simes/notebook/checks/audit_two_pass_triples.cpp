// Exact subdivision for the triple exponents. C++17, no external libraries.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <string>
using namespace std;
using I=long long;
using Box=array<I,6>;
constexpr I S=300000, U=195*S/100, CAP=97*S/100, TAU=49*S/1000, R0=2*S+TAU, INF=20*S, GAP=S/2500;
constexpr I delta=1; // 1/300000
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
I degree(I x,I r){return r>=S/500?max(0LL,up(x*S*S,S*S+r*r)-S-TAU/2):x-S;}
// First pass. The full count loses .010 and the count through r<=.5 loses nothing.
I loss(I high){return high>S/2?S/100:0;}
I coarse_deg(I x,I r,I high){
    if(r<S/500)return x-S;
    return min(x-S,max(0LL,up(x*S*S,S*S+r*r)-S+(2*high*high>=S*S ? S/200:0)));
}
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
// The tilt held fixed at the center is used on the entire rectangle.
// The difference to the triangle bound is concave in each separate variable.
struct Tilt {
    I a,b,c;
    Tilt(I x,I y,I z,I r,I s,I t) {
        a=x*S/(S+r+s); b=y*S/(S+r+t); c=z*S/(S+s+t);
        for(int i=0;i<6;i++){
            a=max(0LL,x-(r*b+s*c)/S);
            b=max(0LL,y-(r*a+t*c)/S);
            c=max(0LL,z-(s*a+t*b)/S);
        }
    }
    I eval(I x,I y,I z,I r,I s,I t) const {
        I u=(2*(x*a+y*b+z*c)-a*a-b*b-c*c)*S-2*(r*a*b+s*a*c+t*b*c);
        return u>=0 ? u/(S*S) : -up(-u,S*S);
    }
};
I edge(I x,I y,I r){return J(min(x,y),max(x,y),r);}
I corners(const Box& lo,const Box& hi){
    Box m;
    for(int i=0;i<6;i++)m[i]=(lo[i]+hi[i])/2;
    const Tilt first(root(S*m[0]),root(S*m[1]),root(S*m[2]),m[3],m[4],m[5]);
    const Tilt joint(S,S,S,m[3],m[4],m[5]);
    I result=INF;
    for(int q=0;q<8;q++){
        I r=q&1?hi[3]:lo[3],s=q&2?hi[4]:lo[4],t=q&4?hi[5]:lo[5];
        I h=joint.eval(S,S,S,r,s,t);
        if(h<S)return -INF;
        for(int bits=0;bits<8;bits++){
            I x=bits&1?hi[0]:lo[0],y=bits&2?hi[1]:lo[1],z=bits&4?hi[2]:lo[2];
            I rhs=up(edge(x,y,r)+edge(x,z,s)+edge(y,z,t),2)-S-TAU/2;
            I lhs=min(first.eval(root(S*x),root(S*y),root(S*z),r,s,t),(h-S)*x/S+z);
            result=min(result,lhs-rhs);
            if(result<GAP)return result;
        }
    }
    return result;
}
// Rigorous logarithms at v/S. If 1<=w<=2, let u=(w-1)/(w+1).
// The truncated atanh series is rounded down. Error is < 100 units of F.
constexpr I F=1000000000;
array<I,S+1> loglo,loghi;
I smalllog(I w){
    I u=(w-S)*F/(w+S), p=u, tot=0;
    for(I j=1;j<=19;j+=2){
        tot+=2*p/j;
        p=(p*u/F)*u/F;
    }
    return tot;
}
void logtable(){
    I l=smalllog(2*S);
    for(I i=1;i<=S;i++){
        I m=i,h=0;
        while(m<S){h++;m*=2;}
        I v=smalllog(m);
        loglo[i]=v-h*(l+100);
        loghi[i]=v+100-h*l;
    }
}
// The maximum of min(A,B+2y/(1+v))+q log(v) is at the larger of
// the cap crossover and the stationary point, clipped to [0,1].
I moment(I X,I Y,I r,I j,I q){
    I A=j+min({Y-S,degree(Y,r),j-R0}), B=X-S+4*delta;
    I v0=A<=B? S : min(S,max(0LL,up(2*Y*S,A-B)-S));
    I a=0,b=S;
    while(a+1<b){
        I v=(a+b)/2;
        if(q*(S+v)*(S+v)>=2*Y*v*S)a=v;
        else b=v;
    }
    I v=max(b,v0);
    I off=min(A,B+up(2*Y*S,S+v-1)) + (q*loghi[v]+F-1)/F;
    return max(j,off);
}
I tensor_bound(I X,I Y,I Z,I r,I s,I t,I j,I k,I q){
    I a=moment(X,Y,r,j,q),b=moment(X,Z,s,k,q);
    return up(a+b,2)+up(-q*loglo[t],F);
}
struct Proof {
    int mask;
    I tensor=0,faces=0,ok=0,out=0,geo=0,deep=0,least=INF;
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
        if(min({j,k,l})<(mask==7?R0:2*S)){out++;return;}
        I fixed=min({j+min({Z-S,degree(Z,max(s,t)),k-R0,l-R0}),
                     k+min({Y-S,degree(Y,max(r,t)),j-R0,l-R0}),
                     l+min({X-S,degree(X,max(r,s)),j-R0,k-R0})});
        I tri=up(min(j,X+Y)+min(k,X+Z)+min(l,Y+Z),2)-S-TAU/2;
        if(mask==1||mask==2||mask==4) tri=INF;
        I target=min(fixed,tri);
        if(mask!=7){
            I u=loss(R),v=loss(H),w=loss(T);
            target=min({
                j+u+min({Z-S,coarse_deg(Z,max(s,t),max(H,T)),k-2*S+v,l-2*S+w}),
                k+v+min({Y-S,coarse_deg(Y,max(r,t),max(R,T)),j-2*S+u,l-2*S+w}),
                l+w+min({X-S,coarse_deg(X,max(r,s),max(R,H)),j-2*S+u,k-2*S+v})});
            fixed=target;
        }
        I common=tilt(S,S,S,R,H,T);
        I leader=(common-S)*x/S+z;
        if(common<S) leader=z; // replace by a one-coordinate tilt
        I singles=tilt(root(x*S),root(y*S),root(z*S),R,H,T);
        I gap=min(leader,singles)-target;
        if(gap>=GAP){ok++;geo+=(min(leader,singles)-fixed<GAP);least=min(least,gap);return;}
        if(mask==7 && X<=S*14/10 && t>=S/40 && t<=4*S/10){
            for(I q:{S/5,S/4,S*15/100,S*3/10,S/10}){
                I test=min(leader,singles)-tensor_bound(X,Y,Z,r,s,t,j,k,q);
                if(test>=GAP){ok++;tensor++;least=min(least,test);return;}
            }
        }
        if(mask==7 && min({r,s,t})>=S/5){
            I test=corners(lo,hi);
            if(test>=GAP){ok++;faces++;least=min(least,test);return;}
        }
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
int main(int argc,char **argv){
    logtable();
    // Stream the logarithm intervals in reverse order for the separate check.
    if(argc==2 && string(argv[1])=="--logs"){
        for(I i=S;i>=1;i--)cout<<i<<' '<<loglo[i]<<' '<<loghi[i]<<'\n';
        return 0;
    }
    if(argc!=1)return 2;
    cout<<"scale "<<S<<" upper "<<U<<" cap "<<CAP<<" delta "<<delta<<" gap "<<GAP<<endl;
    I yes=0,no=0,tri=0;
    cout<<"first six masks use the first pass, mask 7 uses the second pass"<<endl;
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
            <<" by tensor "<<p.tensor<<" by corners "<<p.faces<<" depth "<<p.deep<<" gap units "<<p.least<<endl;
        yes+=p.ok;no+=p.out;tri+=p.geo;
    }
    cout<<"totals "<<yes<<' '<<no<<' '<<tri<<endl;
}
