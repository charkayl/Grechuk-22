/* Phase XIV. Both factors <= 2*T^6, positive magnitude. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t U;
typedef uint32_t I;
typedef int64_t S;
typedef __int128_t L;
typedef __uint128_t Z;
typedef struct{I n,p[19];} Row;
typedef struct{I np,p[19],a[19];S x;U bound,*cnt;S*hits;int cap;} Run;
static inline int split(Run* w,I j,Z a,Z b){
  if(a>2*w->bound)return 1;
  if(j){
    I k=j-1,p=w->p[k];
    for(I l=0;l<=w->a[k]&&a<=2*w->bound;l++){
      if(!split(w,k,a,b))return 0;
      if(l<w->a[k]){a*=p;b/=p;}
    }
    return 1;
  }
  if(b>2*w->bound)return 1;
  U d=a<b?a:b,v=a<b?b:a;
  U s=w->x<2?v-d:v+d;
  if(s>w->bound)return 1;
  w->cnt[2]++;
  if(!((0x202021202030213ULL>>(s&63))&1))return 1;
  U y=(U)__builtin_sqrt((double)s);
  while(y*y>s)y--;
  while((y+1)*(y+1)<=s)y++;
  if(y*y!=s)return 1;
  if(w->cnt[3]>=w->cap)return 0;
  S* out=w->hits+3*w->cnt[3]++;
  out[0]=w->x;out[1]=y;out[2]=w->x<2?-(S)d:(S)d;
  return 1;
}
__declspec(dllexport) int scan(S lo,S hi,I *rt,I n,S *hits,int cap,U *cnt,I t){
  if(t>200||t<1||lo< -1600000000||hi>1600000001||hi<=lo||hi-lo>524288)return -1;
  I span=hi-lo;Row *table=calloc(span,sizeof(Row));if(!table)return -2;
  for(I j=0;j<n;j++){
    S p=rt[2*j],r=(rt[2*j+1]-lo)%p;
    if(r<0)r+=p;
    for(;r<span;r+=p){
      Row *v=table+r;
      if(v->n>=19){free(table);return -3;}
      v->p[v->n++]=p;
    }
  }
  Run w={0};w.cnt=cnt;w.hits=hits;w.cap=cap;w.bound=(U)t*t*t*t*t*t;
  for(S x=lo;x<hi;x++){
    if(((U)x&3)==3||((x%5+5)%5==4))continue;
    cnt[0]++;
    L g=(L)x*x*x-2;Z b=g<0?-g:g,h=1;
    Row *r=&table[x-lo];w.x=x;w.np=r->n;
    for(I j=0;j<r->n;j++){
      I p=w.p[j]=r->p[j];w.a[j]=0;
      if(b%p){free(table);return -4;}
      do{w.a[j]++;h*=p;b/=p;}while(b%p==0);
    }
    if(b>2*w.bound)continue;
    cnt[1]++;
    /* b is kept on one side. move prime powers from h to b. */
    if(!split(&w,w.np,b,h)){free(table);return -5;}
  }
  free(table);return 0;
}
