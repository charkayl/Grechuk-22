using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;

// Exact exhaustive F_13 computation for degree-six z cases (8,9,6) and (6,6,6).
// K=F_13[theta]/(theta^3-2), conjugation theta -> 3 theta.
class DegreeSix {
 const int P=13, K=2197;
 static int Add(int a,int b){return (a+b)%P;}
 static int Sub(int a,int b){return (a-b+P)%P;}
 static int Enc(int a,int b,int c){return ((a%P)+P)%P + P*(((b%P)+P)%P)+P*P*(((c%P)+P)%P); }
 static int A(int x){return x%P;} static int B(int x){return x/P%P;} static int C(int x){return x/(P*P); }
 static int Mul(int x,int y) {
  int a=A(x),b=B(x),c=C(x),d=A(y),e=B(y),f=C(y);
  return Enc(a*d+2*(b*f+c*e),a*e+b*d+2*c*f,a*f+b*e+c*d);
 }
 static int[] inv=new int[K]; static int Pow(int a,int n){int r=1; for(;n>0;n>>=1,a=Mul(a,a))if((n&1)!=0)r=Mul(r,a);return r;}
 static int[][] MM(int[,] m){int[][] r=new int[m.GetLength(0)][];for(int i=0;i<r.Length;i++){r[i]=new int[m.GetLength(1)];for(int j=0;j<r[i].Length;j++)r[i][j]=m[i,j];}return r;}
 static int[,] Reduce(int[,] aug,int n){
  int rows=aug.GetLength(0); int r=0;
  for(int col=0;col<n;col++) {int p=r; while(p<rows&&aug[p,col]==0)p++; if(p==rows)return null;
   for(int j=col;j<=n;j++){int t=aug[r,j];aug[r,j]=aug[p,j];aug[p,j]=t;}
   int iv=Pow(aug[r,col],11);for(int j=col;j<=n;j++)aug[r,j]=aug[r,j]*iv%P;
   for(int i=0;i<rows;i++)if(i!=r){int t=aug[i,col];for(int j=col;j<=n;j++)aug[i,j]=Sub(aug[i,j],t*aug[r,j]%P);}
   r++;
  }
  for(int i=n;i<rows;i++){bool zero=true;for(int j=0;j<n;j++)if(aug[i,j]!=0)zero=false;if(zero&&aug[i,n]!=0)return null;}
  if(rows!=n)return null;return aug;
 }
 static int[] SolveLinear(int[,] m,int[] v,int n){int[,] a=new int[n,n+1];for(int i=0;i<n;i++){for(int j=0;j<n;j++)a[i,j]=m[i,j];a[i,n]=v[i];}a=Reduce(a,n);if(a==null)return null;int[] x=new int[n];for(int i=0;i<n;i++)x[i]=a[i,n];return x;}
 static int[] AddPoly(int[] a,int[] b){int[] r=new int[Math.Max(a.Length,b.Length)];for(int i=0;i<r.Length;i++)r[i]=((i<a.Length?a[i]:0)+(i<b.Length?b[i]:0))%P;return Trim(r);}
 static int[] MulPoly(int[] a,int[] b){int[] r=new int[a.Length+b.Length-1];for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length;j++)r[i+j]=(r[i+j]+a[i]*b[j])%P;return Trim(r);}
 static int[] Scale(int[] a,int c){int[]r=(int[])a.Clone();for(int i=0;i<r.Length;i++)r[i]=r[i]*c%P;return Trim(r);}
 static int[] Trim(int[]a){int n=a.Length;while(n>0&&a[n-1]==0)n--;if(n==a.Length)return a;int[]r=new int[n];Array.Copy(a,r,n);return r;}
 static int[] DivExact(int[] a,int[] b){a=(int[])a.Clone();int db=b.Length-1;if(db<0)return null;int da=a.Length-1;if(da<db)return a.Length==0?new int[0]:null;int[]q=new int[da-db+1];int il=Pow(b[db],11);for(int k=da-db;k>=0;k--){int c=a[db+k]*il%P;q[k]=c;for(int j=0;j<=db;j++)a[k+j]=Sub(a[k+j],c*b[j]%P);}for(int i=0;i<a.Length;i++)if(a[i]!=0)return null;return Trim(q);}
 static int[] SqRoot(int[] f){f=Trim(f);if(f.Length==0)return new int[0];int deg=f.Length-1;if(deg%2!=0)return null;int m=deg/2,root=-1;for(int i=0;i<P;i++)if(i*i%P==f[deg]){root=i;break;}if(root<0)return null;int[] y=new int[m+1];y[m]=root;int iv2=Pow((2*root)%P,11);
  for(int i=m-1;i>=0;i--){int k=m+i,t=f[k];for(int j=i+1;j<m;j++){int l=k-j;if(l>m||l<0)continue;t=Sub(t,y[j]*y[l]%P);}y[i]=t*iv2%P;}
  int[] yy=MulPoly(y,y);if(yy.Length!=f.Length)return null;for(int i=0;i<f.Length;i++)if(yy[i]!=f[i])return null;return y;
 }
 static int[] EvalTable(int[] f){int[]v=new int[P];for(int t=0;t<P;t++){int x=0;for(int i=f.Length-1;i>=0;i--)x=(x*t+f[i])%P;v[t]=x;}return v;}
 static int[] NormPoly(int s,int b){
  // A=T^2+sT+b, multiply its 3 Frobenius conjugates in K[T].
  int[][] f=new int[3][];for(int q=0;q<3;q++){int ss=Frob(s,q),bb=Frob(b,q);f[q]=new int[]{bb,ss,1};}
  int[] rK=new int[]{1};foreach(var f1 in f){int[] z=new int[rK.Length+f1.Length-1];for(int i=0;i<rK.Length;i++)for(int j=0;j<f1.Length;j++)z[i+j]=AddK(z[i+j],Mul(rK[i],f1[j]));rK=z;}
  int[] d=new int[rK.Length];for(int i=0;i<d.Length;i++){if(B(rK[i])!=0||C(rK[i])!=0)throw new Exception("norm not rational");d[i]=A(rK[i]);}return Trim(d);
 }
 static int AddK(int x,int y){return Enc(A(x)+A(y),B(x)+B(y),C(x)+C(y));}
 static int Frob(int a,int q){int x=a;for(int i=0;i<q;i++)x=Enc(A(x),3*B(x),9*C(x));return x;}
 static int[,] PowTRed(int s,int b){
  // columns indexed i=0..5, two K coefficients (constant,T) for T^i mod A.
  int[,] r=new int[6,2];r[0,0]=1;r[1,1]=1;
  for(int i=2;i<6;i++){int u=r[i-1,0],v=r[i-1,1]; // T*(u+vT) = -b*v +(u-s*v)T
    r[i,0]=Neg(Mul(b,v));
    r[i,1]=SubK(u,Mul(s,v));
  }
  return r;
 }
 static int Neg(int x){return Enc(-A(x),-B(x),-C(x));}
 static int SubK(int x,int y){return Enc(A(x)-A(y),B(x)-B(y),C(x)-C(y));}
 static int[] BaseX(int s,int b,int[,] pows){
  int[,] m=new int[4,4];int[] rhs={1,0,0,0};
  for(int j=0;j<4;j++){int ui=pows[j+2,0],vi=pows[j+2,1];m[0,j]=B(ui);m[1,j]=C(ui);m[2,j]=B(vi);m[3,j]=C(vi);}
  int[] r=SolveLinear(m,rhs,4);if(r==null)return null;
  int u=0,v=0;for(int j=0;j<4;j++){u=AddK(u,Mul(r[j],pows[j+2,0]));v=AddK(v,Mul(r[j],pows[j+2,1]));}
  int[] x=new int[6];x[0]=Sub(0,A(u));x[1]=Sub(0,A(v));for(int j=0;j<4;j++)x[j+2]=r[j];return x;
 }
 static int[] PowT(int[] q){int[]r=new int[2];r[1]=1;for(int i=0;i<q.Length;i++){}return r;}
 static int CubeMod(int x){return x*x%P*x%P;}
 static int[,] Allow=new int[P,P];
 static void Init(){
  for(int d=1;d<P;d++)for(int x=0;x<P;x++){int mask=0;for(int l=1;l<P;l++){int z=d*l%P;int v=Sub(Sub(Mul((2-CubeMod(x)+P)%P,Pow(z,11)),z),0); // (2-x^3)/z - z
    bool sq=false;for(int y=0;y<P;y++)if(y*y%P==v){sq=true;break;}if(sq)mask|=1<<l;
   }Allow[d,x]=mask;}
 }
 static int[] MultiplyF13(int[] a,int[]b){return MulPoly(a,b);}
 static int[] MakeX(int[] bx,int[] d,int q0,int q1,int q2){int[]q={q0,q1,q2};return AddPoly(bx,MulPoly(d,q));}
 static bool NoF13Roots(int[]d){for(int t=0;t<P;t++){int x=0;for(int i=d.Length-1;i>=0;i--)x=(x*t+d[i])%P;if(x==0)return false;}return true;}
 static string Run(bool degree8){
  var lines=new List<string>();long nA=0,nD=0,nLin=0,nq=0,nmask=0,nlambda=0,nhit=0;
  var ss=new List<int>{0,169};for(int j=0;j<P;j++)ss.Add(13+169*j); // theta+j theta^2
  int[] qlead=degree8?new int[]{1}:new int[]{0};
  foreach(int s in ss)for(int b=0;b<K;b++){
   nA++;int[] d=NormPoly(s,b);if(d.Length!=7)continue;if(!NoF13Roots(d))continue;nD++;
   int[,] pows=PowTRed(s,b);int[] bx=BaseX(s,b,pows);if(bx==null)continue;nLin++;
   int[] dv=EvalTable(d),bv=EvalTable(bx);
   if(degree8){for(int q2=1;q2<P;q2++)for(int q0=0;q0<P;q0++)for(int q1=0;q1<P;q1++){
      nq++;int[] x=MakeX(bx,d,q0,q1,q2);if(x.Length!=9)continue;int[] xv=EvalTable(x);int mask=0x1ffe;
      for(int t=0;t<P&&mask!=0;t++){int xt=xv[t],dt=dv[t];mask &= Allow[dt,xt];}
      if(mask==0)continue;nmask++;
      for(int l=1;l<P;l++)if((mask&(1<<l))!=0){nlambda++;int[] z=Scale(d,l);int[] numer=AddPoly(new int[]{2},Scale(MulPoly(MulPoly(x,x),x),P-1));int[] w=DivExact(numer,z);if(w==null)throw new Exception("N not divisible by z");int[] y2=AddPoly(w,Scale(z,P-1));int[] y=SqRoot(y2);if(y!=null&&y.Length==10){nhit++;lines.Add("HIT 8,9,6 s="+s+" b="+b+" lambda="+l+" q="+q0+","+q1+","+q2+" x="+String.Join(",",x)+" y="+String.Join(",",y)+" z="+String.Join(",",z));}}
    }}else{
      for(int q0=1;q0<P;q0++){
       nq++;int[] x=MakeX(bx,d,q0,0,0);if(x.Length!=7)continue;int[] xv=EvalTable(x);int mask=0x1ffe;
       for(int t=0;t<P&&mask!=0;t++)mask &= Allow[dv[t],xv[t]];
       if(mask==0)continue;nmask++;
       for(int l=1;l<P;l++)if((mask&(1<<l))!=0){nlambda++;int[] z=Scale(d,l);int[] numer=AddPoly(new int[]{2},Scale(MulPoly(MulPoly(x,x),x),P-1));int[] w=DivExact(numer,z);if(w==null)throw new Exception("N not divisible by z");int[] y2=AddPoly(w,Scale(z,P-1));int[] y=SqRoot(y2);if(y!=null&&y.Length==7){nhit++;lines.Add("HIT 6,6,6 s="+s+" b="+b+" lambda="+l+" q="+q0+" x="+String.Join(",",x)+" y="+String.Join(",",y)+" z="+String.Join(",",z));}}
      }
    }
   }
  string head="CASE "+(degree8?"8,9,6":"6,6,6")+" s-count="+ss.Count+" b-count="+K+" A="+nA+" no-root-D="+nD+" solved-linear="+nLin+" q-tested="+nq+" pointmask-pass="+nmask+" lambda-tested="+nlambda+" exact-square-hits="+nhit;
  lines.Insert(0,head);return String.Join(Environment.NewLine,lines);
 }
 static void Regression(){
  int count=0;
  for(int j=1;j<=9;j++)for(int l=1;l<P;l++)for(int c=0;c<P;c++){
    int[] g=new int[j+1];g[0]=c;g[j]=l;
    int[] f=MulPoly(g,g);
    if(SqRoot(f)==null)throw new Exception("missed square");
    count++;
  }
  if(SqRoot(new int[]{1,4,4})==null)throw new Exception("2T+1");
  if(SqRoot(new int[]{2,0,1})!=null)throw new Exception("nonsquare");
  Console.WriteLine("PASS (2T+1)^2, T^2+2 nonsquare and "+count+" binomial squares");
 }
 static void Main(string[] args){Init();Regression();string which=args.Length==0?"both":args[0];if(which=="896"||which=="both")Console.WriteLine(Run(true));if(which=="666"||which=="both")Console.WriteLine(Run(false));}
}







