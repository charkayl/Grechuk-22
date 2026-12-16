using System;
using System.Collections.Generic;
class Filter{
 static int p, m, dmax, mode;
 static int[] inv;
 static int mod(int n){ int r=n%p; return r<0?r+p:r; }
 static int deg(int[] a){int j=a.Length-1; while(j>=0&&a[j]==0)--j; return j;}
 static int[] sums(params int[][] aa){
  int[] r=new int[dmax];
  foreach(var a in aa) for(int i=0;i<dmax;i++)r[i]=mod(r[i]+a[i]);
  return r;
 }
 static int[] mul(params int[][] aa){
  int[] r=number(1);
  foreach(var b in aa){
   int[] n=new int[dmax];
   int d=deg(r),e=deg(b);
   if(d+e>=dmax)throw new Exception("degree error");
   for(int i=0;i<=d;i++)for(int j=0;j<=e;j++)n[i+j]=mod(n[i+j]+r[i]*b[j]);
   r=n;
  }
  return r;
 }
 static int[] number(int n){int[] r=new int[dmax];r[0]=mod(n);return r;}
 static int[] scale(int n,int[] a){return mul(number(n),a);}
 static int[][] prep(int a,int U){
  int F=mod(a*a*a-2), V=mod(F*inv[U]), h=mod(3*a*a*inv[F]);
  int D0=mod(F*h*h*inv[4]-3*a),G0=mod(1+h*D0*inv[2]);
  if(F==0||G0==0)throw new Exception("bad prime");
  int[] t=number(0);t[1]=1;
  int[] D=sums(number(D0),scale(-F*inv[4],mul(t,t))), b=sums(D,number(a));
  int[] MM=sums(number(h),t),N=sums(number(h),scale(-1,t));
  int[] u=scale(U,sums(number(1),scale(inv[2],mul(MM,D))));
  int[] v=scale(V,sums(number(1),scale(inv[2],mul(N,D))));
  int[] H=scale(D0*inv[mod(2*G0*F)],D);
  int[] R=scale(U,sums(scale(inv[2],MM),scale(inv[mod(4*G0)],t),H));
  int[] S=scale(V,sums(scale(inv[2],N),scale(-inv[mod(4*G0)],t),H));
  if(deg(sums(mul(u,v),scale(-1,mul(b,b,b)),number(2)))>=0 ||
   deg(sums(mul(v,R),mul(u,S),scale(-3,mul(b,b))))>=0)throw new Exception("algebra");
  int[] A=sums(R,S),B=sums(u,scale(-1,v)),C=sums(mul(R,S),scale(-3,b));
  int[] J=sums(mul(u,S),scale(-1,mul(v,R))),K=scale(-1,mul(u,v));
  int[] uv=mul(u,v);
  int[] a1=(mode&1)>0?mul(u,u):u;
  int[] b1=(mode&2)>0?mul(v,v):v;
  int[] h1=scale(inv[2],mul(uv,b,b));
  int[] r1=(mode&1)>0?sums(h1,scale(-1,mul(v,R))):number(0);
  int[] r2=(mode&2)>0?sums(mul(u,S),scale(-1,h1)):number(0);
  int[] M=mul(a1,b1), E=number(0);
  if(mode!=0){
   int[] ih=number(1),pw=remainder(a1,v);
   for(int j=p*p*p-2;j>0;j>>=1){
    if(j%2>0)ih=remainder(mul(ih,pw),v);
    pw=remainder(mul(pw,pw),v);
   }
   ih=remainder(mul(ih,sums(number(2),scale(-1,mul(a1,ih)))),b1);
   int[] dif=sums(r2,scale(-1,r1));
   E=remainder(sums(r1,mul(a1,remainder(mul(dif,ih),b1))),M);
   if(deg(remainder(sums(E,scale(-1,r1)),a1))>=0 || deg(remainder(sums(E,scale(-1,r2)),b1))>=0)throw new Exception("crt");
  }
  int[] T=sums(mul(v,R),E),L=sums(mul(u,S),scale(-1,E));
  int[] c0=sums(mul(T,u),mul(L,v)), c1=mul(M,B);
  int[] d0=sums(mul(T,L),scale(-3,mul(b,uv))), d1=mul(M,sums(L,scale(-1,T))), d2=scale(-1,mul(M,M));
  int[] den=mul(uv,uv);
  int[][] pols=new int[][]{
    sums(u,v,quotient(mul(c0,d0),den)),
    quotient(sums(mul(c1,d0),mul(c0,d1)),den),
    quotient(sums(mul(c0,d2),mul(c1,d1)),den),
    quotient(mul(c1,d2),den)
  };
  if(mode==0){
   int[][] originals=new int[][]{sums(u,v,mul(A,C)),sums(mul(B,C),mul(A,J)),sums(mul(A,K),mul(B,J)),mul(B,K)};
   for(int i=0;i<4;i++)if(deg(sums(originals[i],scale(-1,pols[i])))>=0)throw new Exception("identity");
  }
  return pols;
 }
 static int rem(int[] f,int n,int[] g,int k){
  int h=inv[g[k]];
  while(n>=k){
   int q=mod(f[n]*h);
   for(int i=k;i>=0;i--) f[i+n-k]=mod(f[i+n-k]-q*g[i]);
   while(n>=0&&f[n]==0)--n;
  }
  return n;
 }
 static int[] copy(int[] x){return (int[])x.Clone();}
 static int[] gcd(int[] x,int[] y,int d,int e){
  while(e>=0){
   int j=rem(x,d,y,e);
   int[] q=x;x=y;y=q;d=e;e=j;
  }
  return x;
 }
 static int[] quotient(int[] x,int[] y){
  int[] r=number(0);
  int d=deg(x),e=deg(y),h=inv[y[e]];
  for(int i=d-e;i>=0;i--){
   int q=mod(x[i+e]*h);
   r[i]=q;
   for(int j=0;j<=e;j++)x[i+j]=mod(x[i+j]-q*y[j]);
  }
  if(deg(x)>=0)throw new Exception("not exact");
  return r;
 }
 static int sf(int[] x){
  int d=deg(x);
  if(d<=0)return d;
  int[] deriv=number(0);
  for(int i=1;i<=d;i++)deriv[i-1]=mod(i*x[i]);
  int e=deg(deriv);
  if(e<0){int[] w=number(0);for(int i=0;i*p<=d;i++)w[i]=x[i*p];return sf(w);}
  int[] g=gcd(copy(x),deriv,d,e);
  int[] simple=quotient(copy(x),g);
  int[] again=gcd(copy(g),copy(simple),deg(g),deg(simple));
  return deg(simple)-deg(again)+sf(quotient(g,again));
 }
 static int[] step(int[] W,int[] P,int[] A){
  int d=deg(W),e=deg(P);
  int[] n=copy(A);
  if(d+e>=dmax)throw new Exception("degree");
  for(int i=0;i<=d;i++)for(int j=0;j<=e;j++)n[i+j]+=W[i]*P[j];
  for(int i=0;i<=d+e;i++)n[i]=mod(n[i]);
  return n;
 }
 static bool low(int[] W){
  int d=deg(W);
  if(d<=2)return true;
  int[] der=number(0);
  for(int i=1;i<=d;i++)der[i-1]=mod(i*W[i]);
  int[] x=copy(W);int n=d,k=deg(der);
  int need=(d-1)/2;
  while(k>=need){
   int j=rem(x,n,der,k);
   int[] q=x;x=der;der=q;n=k;k=j;
  }
  return k==-1&&sf(W)<=2;
 }
 static int[] remainder(int[] x,int[] y){int[] r=copy(x);rem(r,deg(r),y,deg(y));return r;}
 static string show(int[] P){ Array.Resize(ref P,deg(P)+1);return String.Join(",",P);}
 static int eval(int[] poly,int x){int v=0;for(int j=deg(poly);j>=0;j--)v=(v*x+poly[j])%p;return v;}
 static bool[] compat;
 static int[] chars;
 static void fill(int index,int i,int a,int b,int c){
   if(i==p){compat[index]=true;return;}
   fill(index*3,i+1,a,b,c);
   int v=chars[(a+i*(b+c*i))%p];
   if(v!=0)fill(index*3+v,i+1,a,b,c);
 }
 static void init(){
  chars=new int[p];
  for(int j=1;j<p;j++)chars[j]=2;
  for(int j=1;j<p;j++)chars[j*j%p]=1;
  int r=1;for(int j=0;j<p;j++)r*=3;
  compat=new bool[r];
  for(int i=0;i<p;i++)for(int j=0;j<p;j++)for(int k=0;k<p;k++)fill(0,0,i,j,k);
 }
 static void Main(string[] args){
  p=int.Parse(args[0]);mode=int.Parse(args[1]);dmax=44;
  m=5-3*(mode%2+mode/2);
  if((p!=7 && p!=13)||mode<0||mode>3)throw new Exception("parameters");
  inv=new int[p];
  for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
  init();
  int count=0,passed=0,least=100;
  int survivors=0;
  int[] delta=new int[(m+1)*p];
  for(int i=0;i<p;i++){
   int pow=1,cur=0;
   for(int j=0;j<=m;j++){cur=(cur+pow)%p;delta[j*p+i]=cur;pow=pow*i%p;}
  }
  int nt=1;for(int j=0;j<=m;j++)nt*=p;
  for(int a=0;a<p;a++)for(int U=1;U<p;U++){
   int V=mod((a*a*a-2)*inv[U]);
   if(U>p-U||U>V||U>p-V)continue;
   bool skipped=false;for(int j=0;j<a;j++)if(mod(j*j*j-a*a*a)==0)skipped=true;
   if(skipped)continue;
   int[][] c=prep(a,U);
   least=Math.Min(least,sf(c[3]));
   int[] Wtable=new int[2*p*p],values=new int[p];
   for(int i=0;i<p;i++)for(int t=0;t<2*p;t++){
    int value=0;
    for(int r=3;r>=0;r--)value=(value*t+eval(c[r],i))%p;
    Wtable[i*2*p+t]=chars[value];
   }
   for(int j=0;j<nt;j++){
    count++;
    int k=0;
    if(j!=0)for(int z=j;z%p==0;z/=p)k+=p;
    int ix=0;
    for(int i=0;i<p;i++){
      int w=values[i]+(j==0?0:delta[k+i]);
      ix=3*ix+Wtable[i*2*p+w];values[i]=w>=p?w-p:w;
    }
    if(!compat[ix])continue;
    survivors++;
    int[] P=number(0);int q=j;
    for(int i=0;i<=m;i++){P[i]=q%p;q/=p;}
    int[] W=step(step(step(c[3],P,c[2]),P,c[1]),P,c[0]);
    if(!low(W))continue;
    if(++passed<30) Console.WriteLine("a={0}, U={1}, V={2}, P=({3}), W=({4}), sf={5}",a,U,V,show(P),show(W),sf(W));
   }
  }
  Console.WriteLine("mode={0} character filter leaves {1}",mode,survivors);
  Console.WriteLine("p={0} m={1} total={2} passed={3} sfmin={4}",p,m,count,passed,least);
 }
}
