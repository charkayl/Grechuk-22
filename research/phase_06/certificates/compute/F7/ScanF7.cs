using System;
using System.IO;
using System.Collections.Generic;
using System.Diagnostics;
class ScanF7 {
 const int P=7;
 static int Add(int a,int b){int x=a+b; return x>=P?x-P:x;}
 static int Sub(int a,int b){int x=a-b; return x<0?x+P:x;}
 static int Mul(int a,int b){return (a*b)%P;}
 static int[] PMul(int[] a,int[] b,int n){int[] c=new int[n]; for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length && i+j<n;j++)c[i+j]=(c[i+j]+a[i]*b[j])%P;return c;}
 static int[] Power(int[] a,int n,int degree){int[] z=new int[]{1};for(int i=0;i<n;i++)z=PMul(z,a,degree);return z;}
 static void Main(){
  var sw=Stopwatch.StartNew();
  int[][] x3cache=new int[16807][]; int[][] xcache=new int[16807][];
  for(int code=0;code<16807;code++){
   int t=code, e=t%7;t/=7;int d=t%7;t/=7;int c=t%7;t/=7;int b=t%7;t/=7;int a=t%7;
   int[] x=new int[]{e,d,c,b,a,0,6}; xcache[code]=x; x3cache[code]=Power(x,3,19);
  }
  int[][] y4cache=new int[343][], ycache=new int[343][];
  for(int code=0;code<343;code++){
   int tmp=code;int h=tmp%7;tmp/=7;int g=tmp%7;int f=tmp/7;
   int[] y=new int[]{h,g,f,0,1};ycache[(f*7+g)*7+h]=y;
   y4cache[(f*7+g)*7+h]=Power(y,4,17);
  }
  long squareRoots=0;var hits=new List<string>();int[] q=new int[19],w=new int[10];
  for(int xi=0;xi<16807;xi++){
   int[] xc=x3cache[xi];
   for(int yi=0;yi<343;yi++){
    int[] yc=y4cache[yi];
    for(int k=0;k<19;k++)q[k]=Sub(Add(k==0?2:0, Mul(2,k<17?yc[k]:0)), xc[k]);
    // At degrees 17,18 Y^4 contributes zero. q[18] must equal 1.
    if(q[18]!=1)continue;
    w[9]=1;
    for(int deg=17;deg>=9;deg--){int sum=0;for(int i=0;i<=9;i++){int j=deg-i;if(j<0||j>9||i==9||j==9)continue;sum=(sum+w[i]*w[j])%P;}w[deg-9]=Mul(Sub(q[deg],sum),4);}
    bool ok=true;
    for(int deg=0;deg<=8&&ok;deg++){int sum=0;for(int i=0;i<=9;i++){int j=deg-i;if(j>=0&&j<=9)sum=(sum+w[i]*w[j])%P;}if(sum!=q[deg])ok=false;}
    if(!ok)continue; squareRoots++;
    int[] x=xcache[xi], y=ycache[yi];
    int[] x2=PMul(x,x,13), y2=PMul(y,y,9), y3=PMul(y2,y,13), xy=PMul(x,y,11);
    int[] rem=new int[13];for(int i=0;i<13;i++)rem[i]=Sub(i<x2.Length?x2[i]:0,i<y3.Length?y3[i]:0);
    int[][] bases={xy,w,y2,x,y,new int[]{1}};int[] degs={10,9,8,6,4,0};string[] names={"A","k","B","C","D","F"};int[] cs=new int[6];
    for(int z=0;z<6;z++){int lead=bases[z][degs[z]];if(lead==0)throw new Exception("unexpected zero leading term");cs[z]=Mul(rem[degs[z]], lead==1?1:6);for(int i=0;i<bases[z].Length&&i<13;i++)rem[i]=Sub(rem[i],Mul(cs[z],bases[z][i]));}
    bool section=true;for(int i=0;i<13;i++)if(rem[i]!=0)section=false;
    int f=yi/49,g=(yi/7)%7,h=yi%7;int a=xi/2401,b=(xi/343)%7,c=(xi/49)%7,d=(xi/7)%7,e=xi%7;
    hits.Add(String.Format("x=(a,b,c,d,e)=({0},{1},{2},{3},{4}) y=(f,g,h)=({5},{6},{7}) W=[{8}] section={9} coeff=[{10}] rem=[{11}]",a,b,c,d,e,f,g,h,String.Join(",",w),section,String.Join(",",cs),String.Join(",",rem)));
   }
  }
  using(var o=new StreamWriter("F7_results.txt")){o.WriteLine("F7 exhaustive scan; Python-equivalent modular ring arithmetic, compiled C#; traversal 7^8");o.WriteLine("X=-t^6+a t^4+b t^3+c t^2+d t+e; Y=t^4+f t^2+g t+h; W monic degree 9.");o.WriteLine("Test W^2=2-X^3+Y^4/4 in F7; 1/4=2. Each hit records exact coefficient check and section residual.");o.WriteLine("tuples=5764801 monic square roots="+squareRoots+" sectionHits="+hits.FindAll(s=>s.Contains("section=True")).Count+" elapsedSeconds="+sw.Elapsed.TotalSeconds.ToString("F3"));foreach(var s in hits)o.WriteLine(s);}
  Console.WriteLine("tuples=5764801 monic square roots="+squareRoots+" sectionHits="+hits.FindAll(s=>s.Contains("section=True")).Count+" elapsedSeconds="+sw.Elapsed.TotalSeconds.ToString("F3"));
 }
}


