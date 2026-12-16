using System;
using System.Collections.Generic;
class Filter{
 static int p, m, dmax;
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
  int[] M=sums(number(h),t),N=sums(number(h),scale(-1,t));
  int[] u=scale(U,sums(number(1),scale(inv[2],mul(M,D))));
  int[] v=scale(V,sums(number(1),scale(inv[2],mul(N,D))));
  int[] H=scale(D0*inv[mod(2*G0*F)],D);
  int[] R=scale(U,sums(scale(inv[2],M),scale(inv[mod(4*G0)],t),H));
  int[] S=scale(V,sums(scale(inv[2],N),scale(-inv[mod(4*G0)],t),H));
  if(deg(sums(mul(u,v),scale(-1,mul(b,b,b)),number(2)))>=0 ||
   deg(sums(mul(v,R),mul(u,S),scale(-3,mul(b,b))))>=0)throw new Exception("algebra");
  int[] A=sums(R,S),B=sums(u,scale(-1,v)),C=sums(mul(R,S),scale(-3,b));
  int[] J=sums(mul(u,S),scale(-1,mul(v,R))),K=scale(-1,mul(u,v));
  return new int[][]{sums(u,v,mul(A,C)),sums(mul(B,C),mul(A,J)),sums(mul(A,K),mul(B,J)),mul(B,K)};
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
 static string show(int[] P){return String.Join(",",P).TrimEnd('0',',');}
 static void Main(string[] args){
  p=int.Parse(args[0]);m=int.Parse(args[1]);dmax=10+3*m;
  inv=new int[p];
  for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
  int count=0,passed=0,least=100;
  int nt=1;for(int j=0;j<=m;j++)nt*=p;
  for(int a=0;a<p;a++)for(int U=1;U<p;U++){
   int V=mod((a*a*a-2)*inv[U]);
   if(U>p-U||U>V||U>p-V)continue;
   int[][] c=prep(a,U);
   least=Math.Min(least,sf(c[3]));
   for(int j=0;j<nt;j++){
    int[] P=number(0);int q=j;
    for(int i=0;i<=m;i++){P[i]=q%p;q/=p;}
    int[] W=step(step(step(c[3],P,c[2]),P,c[1]),P,c[0]);
    count++;
    if(!low(W))continue;
    if(++passed<30) Console.WriteLine("a={0}, U={1}, V={2}, P=({3}), W=({4}), sf={5}",a,U,V,show(P),show(W),sf(W));
   }
  }
  Console.WriteLine("p={0} m={1} total={2} passed={3} sfmin={4}",p,m,count,passed,least);
 }
}
