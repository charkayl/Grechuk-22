/* Necessary condition for a seeded even-contact conic. p odd prime <=43.
   Values of the pulled-back binary sextic have at most one nonzero
   square class modulo p, including when its reduction vanishes. */
#include <stdint.h>
typedef int64_t I;
static I norm(I a,I b,I c){return a*a*a+2*b*b*b+4*c*c*c-6*a*b*c;}
static I red(I a,I p){a%=p;return a<0?a+p:a;}
static I inv(I a,I p){I b=1;for(I k=0;k<p-2;k++)b=b*a%p;return b;}
#ifdef _WIN32
__declspec(dllexport)
#endif
uint64_t allowed(I x,I u,I p,I m,I n,I r){
    I N=red(norm(1,m,n),p);
    if(!N)return (1ULL<<p)-1;
    I f=inv(N,p), g=red(x*r*((p+1)/2),p),h=red(-(x+r)*((p+1)/2),p);
    I a=1-2*m*n,d=2*n*n-m,e=m*m-n;
    I s=red((d+g*a+2*h*e)*f,p),z=red((e+g*d+h*a)*f,p);
    I D=red((r*r*r-2)*u*u,p);
    I sq[44]={0};for(I i=1;i<p;i++)sq[i*i%p]=1;
    uint64_t ok=0;
    for(I b=0;b<p;b++){
        I B=red(s+b*m,p),C=red(b*n-z,p);
        I l1=2*r*B+2*(1-b),l2=2*r*(1+b)-4*C;
        I c=4*C-2*r*b,j=4*r*C-4*B,k=4*b-4*r*B;
        I l=red(l1+2*c*m+j*n,p),w=red(l2+2*k*n+j*m,p);
        int sign=-1;
        I i;
        for(i=0;i<=p;i++){
            I t=i==p?1:i,y=i==p?0:1;
            I A=red(c*t*t+j*t*y+k*y*y,p),L=red(l*t+w*y,p);
            I v=red(m*A-t*L,p),o=red(n*A-y*L,p);
            I X=red(A+2*C*v-2*B*o,p),Y=red(B*A-b*v,p),Z=red(b*o-C*A,p);
            I val=red(4*N*N*norm(X,Y,Z)+D*norm(A,v,o),p);
            if(!val)continue;
            if(sign>=0&&sign!=sq[val])break;
            sign=(int)sq[val];
        }
        if(i>p)ok|=1ULL<<b;
    }
    return ok;
}
