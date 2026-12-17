/* Exact x blocks, paired factors u,v of x^3-2, for |x|<=10^8.
   All state is local to the call. Rebuild with zig cc -O3 -shared.
   The single driver must provide the complete list of (prime,cube-root) pairs. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t U;
typedef __uint128_t Z;
typedef uint32_t I;
typedef int64_t S;
typedef __int128_t L;
#define API __declspec(dllexport)
#define INLINE static inline __attribute__((always_inline))
static const int bases[]={2,3,5,7,11,13,17,19,23,29,31,37,41};
typedef struct {Z n,one;U inv;} Mod;
static Mod setup(Z n){
    U a=(U)n, t=1;
    for(int i=0;i<6;i++)t*=2-a*t;
    int bits=n>>63 ? 96:64;
    Mod m={n,((Z)1<<bits)%n,0-t};return m;
}
INLINE U mm64(U a,U b,Mod m){
    Z x=(Z)a*b;
    U l=x, q=l*m.inv;
    U t=(x>>64)+(((Z)q*(U)m.n)>>64)+(l!=0);
    return t>=m.n?t-(U)m.n:t;
}
INLINE Z mm96(Z a,Z b,Mod m){
    Z t=0;
    for(int j=0;j<3;j++){
        t+=(I)a*b; a>>=32;
        t=(t+(I)((U)t*m.inv)*m.n)>>32;
    }
    return t>=m.n?t-m.n:t;
}
INLINE Z gcdz(Z a,Z b){while(b){Z c=a%b;a=b;b=c;}return a;}
INLINE U gcd64(U a,U b){while(b){U c=a%b;a=b;b=c;}return a;}
/* Only called after removing all prime factors <= sieve_cut, at least 41. */
#define METHODS(T,MUL,GCD,NAME) \
static int isprime##NAME(Mod m){ \
    T n=m.n,d=n-1,one=m.one; int s=0;while(!(d&1)){d>>=1;s++;} \
    int lim=n<((Z)1<<64)?12:13; \
    for(int i=0;i<lim;i++){ \
        T v=one,b=((Z)one*bases[i])%n; \
        for(T t=d;t;t>>=1){if(t&1)v=MUL(v,b,m);b=MUL(b,b,m);} \
        if(v==one || v==n-one)continue; \
        int u=1;while(u<s && v!=n-one){v=MUL(v,v,m);u++;} \
        if(v!=n-one)return 0; \
    }return 1; \
} \
static T factor##NAME(Mod m){ \
    T n=m.n,one=m.one; \
    for(I seed=1;seed<=32;seed++){ \
        T y=one,c=(Z)one*seed%n; \
        for(I steps=1;steps<=4194304;steps*=2){ \
            T anchor=y;int fail=0; \
            for(I i=0;i<steps;i++){y=MUL(y,y,m)+c;if(y>=n)y-=n;} \
            for(I k=0;k<steps;k+=96){ \
                T prod=one;I end=k+96;if(end>steps)end=steps; \
                for(I i=k;i<end;i++){y=MUL(y,y,m)+c;if(y>=n)y-=n; \
                  T diff=anchor>y?anchor-y:y-anchor;prod=MUL(prod,diff,m);} \
                T g=GCD(prod,n);if(g==n){fail=1;break;}if(g>1)return g; \
            }if(fail)break; \
        } \
    }return 0; \
}
METHODS(U,mm64,gcd64,64)
METHODS(Z,mm96,gcdz,96)
typedef struct {Z p[84];int len;U count[4];S *hits;I cap;} Work;
static int split(Z n,Work *w, U cut2){
    if(n==1)return 1;
    if(n<=cut2){w->p[w->len++]=n;return 1;}
    Mod m=setup(n);int big=(n>>63)!=0;
    if(big?isprime96(m):isprime64(m)){w->p[w->len++]=n;return 1;}
    Z p=big?factor96(m):factor64(m);
    if(p<=1||p>=n||n%p)return 0;
    return split(p,w,cut2)&&split(n/p,w,cut2);
}
static U sqrtz(Z n){
    if(n<2)return (U)n;
    int l=(n>>64)?128-__builtin_clzll(n>>64):64-__builtin_clzll((U)n);
    U v=(U)1<<((l+1)>>1);
    for(;;){U u=(v+(U)(n/v))>>1;if(u>=v)return v;v=u;}
}
static int divs(Work*w, int i,Z left,Z right,S x,const uint8_t *ok){
    if(left>right)return 1;
    if(i<w->len){
        int j=i+1;Z p=w->p[i];
        while(j<w->len&&w->p[j]==p)j++;
        for(int k=i;k<=j&&left<=right;k++){
            if(!divs(w,j,left,right,x,ok))return 0;
            if(k<j){left*=p;right/=p;}
        }return 1;
    }
    w->count[1]++;
    Z s=x<=1?right-left:right+left;
    if(!ok[(I)(s%20160)])return 1;
    w->count[2]++;
    U y=sqrtz(s);
    if((Z)y*y!=s)return 1;
    if(w->count[3]>=w->cap)return 0;
    S *p=w->hits+3*w->count[3]++;
    p[0]=x;p[1]=y;p[2]=x<=1?-(S)left:(S)left;return 1;
}
typedef struct {I p[24],n;} Row;
API int scan(S lo,S hi,I cut,I *roots,I nr,S *hits,I cap,U *tot){
    if(hi<=lo||hi-lo>524288||lo< -100000000||hi>100000001||cut<41)return -1;
    I size=(I)(hi-lo);
    Row *table=calloc(size,sizeof(Row));if(!table)return -2;
    for(I i=0;i<nr;i++){
        S p=roots[2*i],a=roots[2*i+1];
        S start=(a-lo)%p; if(start<0)start+=p;
        for(S j=start;j<size;j+=p){
            Row *row=table+j;
            if(row->n>=24){free(table);return -3;}
            row->p[row->n++]=p;
        }
    }
    uint8_t ok[20160]={0};
    for(I r=0;r<20160;r++)ok[(r*r)%20160]=1;
    Work w={0};w.hits=hits;w.cap=cap;int result=0;
    for(S x=lo;x<hi;x++){
        if((((U)x&3)==3)||((x%5+5)%5==4))continue;
        Row *row=table+(x-lo);
        L g=(L)x*x*x-2;Z n=g<0?-g:g,b=n;w.len=0;
        for(I k=0;k<row->n;k++){
            U p=row->p[k];if(b%p){result=-4;break;}
            do{w.p[w.len++]=p;b/=p;}while(b%p==0);
        }
        if(result)break;
        if(!split(b,&w,(U)cut*cut)){result=-5;break;}
        Z v=1;
        for(int i=0;i<w.len;i++){
            Z p=w.p[i];v*=p;int j=i;
            while(j>0 && w.p[j-1]>p){w.p[j]=w.p[j-1];j--;}w.p[j]=p;
        }
        if(v!=n){result=-6;break;}
        w.count[0]++;
        if(!divs(&w,0,1,n,x,ok)){result=-7;break;}
    }
    memcpy(tot,w.count,sizeof(w.count));free(table);return result;
}
API int testmul(U *buf,int count){
    for(int i=0;i<count;i++){
        Z n=((Z)buf[4*i+1]<<64)+buf[4*i];n|=1;
        if(n<=1)continue;
        Mod m=setup(n);
        Z a=((Z)buf[4*i+2]*buf[4*i+3])%n,b=n-a;
        Z x=a,y=b;
        for(int k=0;k<5;k++){
            Z v=n>>63?mm96(x,y,m):mm64(x,y,m);
            if((n>>63?mm96(v,m.one,m):mm64(v,m.one,m))!=v)return -1;
            if(v>=n)return -2;
            x=y;y=v;
        }
        buf[4*i+2]=y;buf[4*i+3]=y>>64;
    }return 1;
}
