// Degree-nine z over F13. Compile with csc /optimize+ /out:NormNine.exe NormNine.cs
// No heuristic pruning. Plain arrays allow .NET Framework 4.  Output rows ordered by s,b,c,lambda.
using System;
using System.Collections.Generic;
using System.Threading.Tasks;
class NormNine {
 const int q=2197;
 static int[] inv={0,1,7,9,10,8,11,2,5,3,4,6,12},root=new int[13],n=new int[q],pm=new int[13*13*13];
 static int[][] mul=new int[q][],sub=new int[q][];
 static int[] hc=new int[10*10];
 static int[] sel={0,169,13,182,351,689,1196}; // s=0,theta^2, theta+j theta^2, j=0,1,2,4,7
 static int enc(int x,int y,int z){return x%13+13*(y%13)+169*(z%13);}
 static void Init(){
  for(int i=0;i<13;i++) {if(i!=0 && i*inv[i]%13!=1)throw new Exception();root[i]=-1;}
  for(int i=6;i>=0;i--)root[i*i%13]=i;
  for(int i=0;i<q;i++){
   int a=i%13,b=i/13%13,c=i/169;
   n[i]=(a*a*a+2*b*b*b+4*c*c*c+13000-6*a*b*c)%13;
   if(i>0 && n[i]==0)throw new Exception();
   mul[i]=new int[q];sub[i]=new int[q];
   for(int j=0;j<q;j++){
    int d=j%13,e=j/13%13,f=j/169;
    mul[i][j]=enc(a*d+2*(c*e+b*f),a*e+b*d+2*c*f,a*f+b*e+c*d);
    sub[i][j]=enc(a+13-d,b+13-e,c+13-f);
   }
  }
  for(int t=0;t<10;t++){
   int den=1;int[] v=new int[10];v[0]=1;
   for(int j=0;j<10;j++)if(t!=j){
    den=den*(t+13-j)%13;
    for(int k=9;k>=0;k--)v[k]=((k>0?v[k-1]:0)+(13-j)*v[k])%13;
   }
   for(int k=0;k<10;k++)hc[10*t+k]=v[k]*inv[den]%13;
  }
  for(int d=1;d<13;d++)for(int x=0;x<13;x++)for(int l=1;l<13;l++){
    int z=d*l%13;if(root[((2199-x*x*x)*inv[z]+13-z)%13]>=0)pm[d*13+x]|=1<<l;
  }
 }
 // Solve for x3,...,x7.  The theta,theta^2 coefficients of 1,T,T^2 vanish.
 static int Solve(int s,int b,int c,int[] w,int[] h,int[] x){
  int u=0,v=0,r=1;
  for(int j=0;j<5;j++){
    int u1=sub[0][mul[c][r]],v1=sub[u][mul[b][r]],r1=sub[v][mul[s][r]];
    u=u1;v=v1;r=r1;
    int k=3*j; h[k]=u%13;h[k+1]=v%13;h[k+2]=r%13;
    w[j]=u/13%13;w[j+6]=u/169;w[j+12]=v/13%13;w[j+18]=v/169;w[j+24]=r/13%13;w[j+30]=r/169;
  }
  w[5]=1;w[11]=w[17]=w[23]=w[29]=w[35]=0;
  for(int i=0;i<5;i++){
    int p=i*7, k=p;
    while(k<36 && w[k]==0)k+=6;
    if(k>=36)return 0;
    if(k!=p)for(int j=0;j<6-i;j++){int m=w[p+j];w[p+j]=w[k+j];w[k+j]=m;}
    int iv=inv[w[p]];
    for(int j=1;j<6-i;j++)w[p+j]=w[p+j]*iv%13;
    for(k=p+6;k<36;k+=6){
     int t=13-w[k];if(t==13)continue;
     for(int j=1;j<6-i;j++)w[k+j]=(w[k+j]+t*w[p+j])%13;
    }
  }
  if(w[35]!=0)return 1;
  for(int i=4;i>=0;i--){int t=w[6*i+5];for(int j=i+1;j<5;j++)t+=(13-w[6*i+j])*x[j+3];x[3+i]=t%13;}
  for(int i=0;i<3;i++){int t=0;for(int j=0;j<5;j++)t+=h[3*j+i]*(13-x[j+3]);x[i]=t%13;}
  return x[7]!=0?7:(x[6]!=0?6:2);
 }
 static int[] Conv(int[] a,int[] b) {
   int[] f=new int[a.Length+b.Length-1];
   for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length;j++)f[i+j]=(f[i+j]+a[i]*b[j])%13;
   return f;
 }
 static string Row(int[] a){return string.Join(",",a);}
 static string Test(int[] x,int[] ds,int l,int a){
   int[] z=new int[10];
   for(int k=0;k<10;k++)for(int j=0;j<10;j++)z[k]=(z[k]+hc[j*10+k]*ds[j]*l)%13;
   if(z[9]!=l)throw new Exception("interpolation");
   int[] f=Conv(x,Conv(x,x)),g=new int[13];
   for(int i=0;i<f.Length;i++)f[i]=(13-f[i])%13;
   f[0]=(f[0]+2)%13;
   for(int i=12;i>=0;i--){
    int t=g[i]=f[i+9]*inv[l]%13;
    for(int j=0;j<=9;j++)f[i+j]=(f[i+j]+(13-t)*z[j])%13;
   }
   for(int i=0;i<f.Length;i++)if(f[i]!=0)throw new Exception("nonzero remainder");
   for(int i=0;i<10;i++)g[i]=(g[i]+13-z[i])%13;
   int m=12;while(m>=0 && g[m]==0)m--;
   if(m<0 || m==0)throw new Exception("constant y");
   if(m%2!=0 || root[g[m]]<0)return null;
   int b=m/2;
   int[] y=new int[b+1];y[b]=root[g[m]];
   for(int i=b-1;i>=0;i--){
     int t=g[b+i];for(int j=i+1;j<b;j++)t+=(13-y[j])*y[b+i-j];
     y[i]=t*inv[2*y[b]%13]%13;
   }
   int[] yy=Conv(y,y);for(int i=0;i<=m;i++)if(yy[i]!=g[i])return null;
   return "HIT "+a+" "+b+" "+Row(x)+" "+Row(y)+" "+Row(z);
 }
 static string Run(int s){
   long[] cnt=new long[12];var ans=new List<string>();
   var w=new int[36];var h=new int[15];var x=new int[8];var ds=new int[13];var ts=new int[13];
   for(int b=0;b<q;b++){
    for(int j=0;j<13;j++){int jj=j*j%13;ts[j]=sub[sub[sub[0][jj*j%13]][mul[jj][s]]][mul[j][b]];}
    for(int c=0;c<q;c++){
     int a=Solve(s,b,c,w,h,x);cnt[a]++;
     if(a<6)continue;
     int mask=8190;
     for(int j=0;j<13 && mask!=0;j++){
      int d=ds[j]=n[sub[c][ts[j]]];int xx=x[a];
      for(int i=a-1;i>=0;i--)xx=(xx*j+x[i])%13;
      mask&=pm[13*d+xx];
     }
     if(mask==0)continue;
     cnt[8]++;
     for(int l=1;l<=12;l++)if((mask & (1<<l))!=0){
        cnt[9]++;
        string st=Test(x,ds,l,a);
        if(st!=null){cnt[10]++;ans.Add(st+" "+s+" "+b+" "+c);}
     }
    }
   }
   return "S "+s+" counts "+string.Join(",",cnt)+"\n"+string.Join("\n",ans);
 }
 static void Main(){
   Init();var ans=new string[sel.Length];
   Parallel.For(0,sel.Length,new ParallelOptions{MaxDegreeOfParallelism=4},i=>{ans[i]=Run(sel[i]);});
   foreach(string a in ans)Console.WriteLine(a);
 }
}
