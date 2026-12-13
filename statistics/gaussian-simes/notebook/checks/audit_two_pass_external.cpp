// Real-interval checks for the configurations of three or four weak vertices
// adjacent to one further vertex. All certified comparisons are integer ones.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <cstdlib>
#include <string>
using namespace std;
using I=long long;
using Box=array<I,4>;
constexpr I S=300000,G=95*S/100,U=S+G,CAP=97*S/100,D=1,Y=7*S/4;
constexpr I GAP=S/1000,F=1000000000;
I up(I a,I b){return (a+b-1)/b;} // only nonnegative a
I root(I n){
    I v=sqrt(double(n));
    while((v+1)*(v+1)<=n)v++;
    while(v*v>n)v--;
    return v;
}
I smalllog(I w){
    I t=(w-S)*F/(w+S),p=t,ret=0;
    for(I i=1;i<=19;i+=2){
        ret+=2*p/i;
        p=(p*t/F)*t/F;
    }
    return ret;
}
array<I,S+1> loglo,loghi;
void init(){
    I l=smalllog(2*S);
    for(I i=1;i<=S;i++){
        I w=i,h=0;
        while(w<S){w*=2;h++;}
        loglo[i]=smalllog(w)-h*(l+100);
        loghi[i]=smalllog(w)+100-h*l;
    }
}
// inf_{0<v<=1} max(M,2Uv/(1+v)) - q log(v)
I norm_bound(I M,I q){
    I p=0,b=S;
    while(p+1<b){
        I t=(p+b)/2;
        if(q*(S+t)*(S+t)>=2*U*t*S)p=t;
        else b=t;
    }
    I cross=M>=U?S:min(S,up(M*S,2*U-M));
    I v=max(cross,b);
    return max(M,2*U*(v-1)/(S+v-1)) - (q*loghi[v]+F-1)/F;
}
I d(I X,I r){
    I h=max(0LL,(root(X*S)+1)*S-r*root(U*S));
    // h^2 can exceed 64 bits.
    return X-I(((__int128)h*h+S*(S*S-r*r)-1)/(S*(S*S-r*r)));
}
I htilt(const Box& R,int k,I lo){
    I s=S,t=S*S;
    for(int i=0;i<k;i++){s-=R[i];t-=R[i]*R[i];}
    I v=s<=0 ? 0 : s*S*S/t;
    I ret=(2*S-v)*v*S;
    for(int i=0;i<k;i++){
        I u=max(lo,S-R[i]*v/S);
        ret-=S*(S-u)*(S-u)+2*u*v*R[i];
    }
    return max(0LL,ret/(S*S)); // the zero tilt is always available
}
struct Cover {
    int k,mode;
    I count=0,tensor=0,pairs=0,least=U,nodes=0;
    I tau() const{return k==4 ? 98*S/1000 : (mode==2?14*S/100:49*S/1000);}
    I bound(const Box& L,const Box& R){
        I H=htilt(R,k,k==3&&mode==0?14*S/15:4*S/5);
        I bias=(k-2)*(S-G)-G-(k*(k-1)+2*k)*D+H;
        if(bias>=GAP)return bias;
        Box A{},B{},pairable{};
        I a=d(S,L[0]);
        B[0]=(k==3&&mode==1?min(G/3+a,d(U,L[0])):a);
        for(int i=1;i<k;i++){
            I r=L[i],V=(k==4&&i>mode?Y:U);
            A[i]=r<S/500?0:min(G/3,V*r*r/(S*S+r*r)+tau()/2+(U-V)/3);
            B[i]=min(G/3+d(S,r),d(V,r)+(U-V)/3);
            if(k==4&&V==U&&r>=3*S/1000&&R[i]<=S/5)pairable[i]=r;
        }
        I base=0,best=0;
        for(int i=0;i<k;i++){
            if(L[i]<D)continue; // only use a guaranteed strong edge
            I val=B[i],p=0;
            for(int j=0;j<k;j++)if(j!=i){
                val+=A[j];
                for(int l=1;l<j;l++)if(l!=i)
                    p=max(p,3*(pairable[j]*pairable[l]/S-D));
            }
            base=max(base,val);
            best=max(best,val+p);
        }
        if(bias+base>=GAP)return bias+base;
        if(bias+best>=GAP){pairs++;return bias+best;}
        if(k==3&&mode==0&&L[0]>=D){
            for(I q:{S/5,18*S/100,21*S/100,14*S/100}){
                I pa=min(G+a,norm_bound(max(0LL,2*a+tau()),q));
                I pb=min({G-14*S/100,norm_bound(0,q),-(q*loghi[D]+F-1)/F-14*S/100});
                for(int i:{1,2})if(L[i]>=D){
                    I w=(pa+pb)/2-up(-q*loglo[L[i]],F)+A[3-i];
                    if(3*bias+base+2*w>=3*GAP){
                        tensor++;
                        return bias+(base+2*w)/3;
                    }
                }
            }
        }
        return bias+best;
    }
    void visit(Box L,Box R){
        nodes++;
        I v=bound(L,R);
        if(v>=GAP){count++;least=min(least,v);return;}
        int j=0;
        for(int i=1;i<k;i++)if(R[i]-L[i]>R[j]-L[j])j=i;
        I m=(L[j]+R[j])/2;
        if(m<=L[j]){
            cerr<<"failed k "<<k<<" mode "<<mode<<" lower "<<v<<endl;
            for(int i=0;i<k;i++)cerr<<L[i]<<".."<<R[i]<<' ';
            cerr<<endl;exit(1);
        }
        Box M=R;M[j]=m;visit(L,M);
        L[j]=m;visit(L,R);
    }
};
int main(int argc,char **argv){
    init();
    if(argc==2 && string(argv[1])=="--logs"){
        for(I i=S;i>=1;i--)cout<<i<<' '<<loglo[i]<<' '<<loghi[i]<<'\n';
        return 0;
    }
    if(argc!=1)return 2;
    cout<<"scale "<<S<<" gamma "<<G<<" cap "<<CAP<<" delta "<<D<<endl;
    for(int k:{3,4})for(int m=0;m<k;m++){
        Cover c{k,m};
        c.visit(Box{},Box{CAP,CAP,CAP,k==3?0:CAP});
        cout<<"size "<<k<<" case "<<m<<" tau "<<c.tau()<<" boxes "<<c.count
            <<" tensor "<<c.tensor<<" paired "<<c.pairs<<" min "<<c.least<<endl;
    }
}
