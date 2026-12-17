/* Large root generator and distributor. Build as an extension of smooth.c. */
#include "smooth.c"
static U powmod(U b,U e,U p){
  U a=1;
  while(e){if(e&1)a=a*b%p;b=b*b%p;e>>=1;}
  return a;
}
__declspec(dllexport) int gen(I low,I high,I *pr,I len,I *out,I cap,U *tot){
  if(low<10000001||high>2000000001||high<=low||high-low>25000000)return -1;
  uint8_t *flags=calloc(high-low,1);if(!flags)return -2;
  for(I i=0;i<len;i++){
    U d=pr[i];
    if(d*d>=high)break;
    U g=(low+d-1)/d*d;if(g<d*d)g=d*d;
    for(;g<high;g+=d)flags[g-low]=1;
  }
  I k=0;
  for(U p=low;p<high;p++){
    if(flags[p-low])continue;
    tot[0]++;
    U a[3];int cnt;
    if(p%3==2){cnt=1;a[0]=powmod(2,(2*p-1)/3,p);}
    else{
      if(powmod(2,(p-1)/3,p)!=1)continue;
      cnt=3;U m=p-1,v=1;
      while(m%3==0){m/=3;v*=3;}
      U g=2;while(g<p&&powmod(g,(p-1)/3,p)==1)g++;
      if(g==p){free(flags);return -3;}
      U t=powmod(g,m,p),w=powmod(t,v/3,p);
      a[0]=powmod(2,(m%3==1?2*m+1:m+1)/3,p);
      for(U i=0;i<v/3&&a[0]*a[0]%p*a[0]%p!=2;i++)a[0]=a[0]*t%p;
      a[1]=a[0]*w%p;a[2]=a[1]*w%p;
      if(a[0]==a[1]||a[0]==a[2]||a[1]==a[2]){free(flags);return -4;}
      tot[1]++;
    }
    for(int j=0;j<cnt;j++){
      U b=a[j];if(k>=cap||b*b%p*b%p!=2){free(flags);return -5;}
      out[2*k]=p;out[2*k+1]=b;k++;
    }
  }
  free(flags);return k;
}
/* n consecutive blocks of length 2^19, truncated at high */
__declspec(dllexport) int group(S low,S high,I *rt,I len,I *out,I cap,I *counts){
  if(high<=low||high-low>134217728)return -1;
  for(I i=0;i<len;i++){
    S p=rt[2*i],a=rt[2*i+1],r=(a-low)%p;if(r<0)r+=p;
    for(;r<high-low;r+=p){
      S x=r+low;
      if(((U)x&3)==3||((x%5+5)%5==4))continue;
      I j=r>>19;I k=counts[j]++;
      if(k>=cap)return -2;
      U off=2*((U)j*cap+k);out[off]=p;out[off+1]=a;
    }
  }
  return 0;
}
