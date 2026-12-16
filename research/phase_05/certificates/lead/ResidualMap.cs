// Independent rectangular linear system. No restriction on s beyond affine source normalization.
// p=7: k=1,2,3. p=13: k=3 (the parts where deg x < 9).
using System;
using System.Collections.Generic;
using System.Threading.Tasks;
class ResidualMap {
 static int p,Q;
 static int[] inv,root,mask;
 static int[][] mult,plus;
 static int[] neg,nm;
 static void init(){
   Q=p*p*p; inv=new int[p];root=new int[p];mask=new int[p*p];
   for(int i=0;i<p;i++){root[i]=-1;for(int j=0;j<p;j++)if(i*j%p==1)inv[i]=j;}
   for(int i=p/2;i>=0;i--)root[i*i%p]=i;
   mult=new int[Q][];plus=new int[Q][];neg=new int[Q];nm=new int[Q];
   for(int i=0;i<Q;i++){
     mult[i]=new int[Q];plus[i]=new int[Q];
     int a=i%p,b=i/p%p,c=i/p/p;
     neg[i]=(p-a)%p+p*((p-b)%p)+p*p*((p-c)%p);
     nm[i]=(a*a*a+2*b*b*b+4*c*c*c+6*Q-6*a*b*c)%p;
     if(i>0&&nm[i]==0)throw new Exception();
     for(int j=0;j<Q;j++){
       int d=j%p,e=j/p%p,f=j/p/p;
       mult[i][j]=(a*d+2*b*f+2*c*e)%p+p*((a*e+b*d+2*c*f)%p)+p*p*((a*f+b*e+c*d)%p);
       plus[i][j]=(a+d)%p+p*((b+e)%p)+p*p*((c+f)%p);
     }
   }
   for(int i=0;i<p;i++)for(int j=1;j<p;j++)for(int l=1;l<p;l++){
     int z=j*l%p;
     if(root[((2+Q-i*i*i)*inv[z]+p-z)%p]>=0) mask[i*p+j]|=1<<l;
   }
 }
 static int[] mul(int[] a,int[] b){
   int[] g=new int[a.Length+b.Length-1];
   for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length;j++)g[i+j]=(g[i+j]+a[i]*b[j])%p;
   return g;
 }
 static int[] norm(int[] A){
   int k=A.Length-1;int[] a=new int[k+1],b=new int[k+1],c=new int[k+1];
   for(int i=0;i<=k;i++){a[i]=A[i]%p;b[i]=A[i]/p%p;c[i]=A[i]/p/p;}
   int[] l=mul(a,mul(a,a)),m=mul(b,mul(b,b)),n=mul(c,mul(c,c)),o=mul(a,mul(b,c));
   for(int i=0;i<l.Length;i++)l[i]=(l[i]+2*m[i]+4*n[i]+(p-6)*o[i])%p;
   return l;
 }
 static string Test(int[]x,int[]D,int l) {
   int k=D.Length-1;int[] f=mul(x,mul(x,x)),z=new int[k+1];
   for(int i=0;i<f.Length;i++)f[i]=(p-f[i])%p;
   f[0]=(f[0]+2)%p;
   for(int i=0;i<=k;i++)z[i]=D[i]*l%p;
   int[] gap=new int[Math.Max(k+1,f.Length-k)];
   for(int i=f.Length-1;i>=k;i--){
     int a=gap[i-k]=f[i]*inv[l]%p;
     for(int j=0;j<=k;j++)f[i-k+j]=(f[i-k+j]+(p-a)*z[j])%p;
   }
   foreach(int t in f)if(t!=0)throw new Exception();
   for(int i=0;i<=k;i++)gap[i]=(gap[i]+p-z[i])%p;
   int m=gap.Length-1;while(m>=0&&gap[m]==0)m--;
   if(m<1)throw new Exception("constant y");
   if(m%2==1 || root[gap[m]]<0 || (p==7 && m>8))return null;
   int[] y=new int[1+m/2];int b=m/2;y[b]=root[gap[m]];
   for(int i=1;i<=b;i++){
     int t=gap[m-i];for(int j=1;j<i;j++)t+=(p-y[b-j])*y[b-i+j];
     y[b-i]=inv[2*y[b]%p]*t%p;
   }
   int[] r=mul(y,y);for(int i=0;i<=m;i++)if(r[i]!=gap[i])return null;
   int deg=x.Length-1;while(x[deg]==0)deg--;
   return "HIT "+deg+" "+b+" "+k+" "+string.Join(",",x)+" "+string.Join(",",y)+" "+string.Join(",",z);
 }
 static int eval(int[] w,int t){int r=0;for(int i=w.Length-1;i>=0;i--)r=plus[mult[r][t]][w[i]];return r;}
 static string scan(int k,int s){
   int a=k==1?2:k==2?4:p==7?6:7;
   int[] A=new int[k+1];A[k]=1;A[k-1]=s;
   int[] pow=new int[(a+1)*k],M=new int[(a-k+2)*2*k],x=new int[a+1];
   int w=a-k+2; // augmented columns
   var rows=new List<string>();long[] count=new long[6];
   int end=k==1?1:k==2?Q:Q*Q;
   for(int code=0;code<end;code++){
     if(k>=2)A[0]=code%Q;if(k==3)A[1]=code/Q;
     count[0]++;
     pow[(k-1)*k+k-1]=1;
     for(int i=k;i<=a;i++){
       int last=neg[pow[i*k-1]];
       for(int j=0;j<k;j++){
          int v=pow[i*k+j]=plus[(j==0?0:pow[(i-1)*k+j-1])][mult[last][A[j]]];
          M[(2*j)*w+i-k]=v/p%p; M[(2*j+1)*w+i-k]=v/p/p;
       }
     }
     for(int i=0;i<2*k;i++)M[i*w+w-1]=i==0?1:0;
     bool ok=true;
     for(int i=0;i<w-1;i++){
       int h=i;while(h<2*k && M[h*w+i]==0)h++;
       if(h==2*k){ok=false;break;}
       for(int j=i;j<w;j++){int t=M[h*w+j];M[h*w+j]=M[i*w+j];M[i*w+j]=t;}
       int u=inv[M[i*w+i]];
       for(int j=i;j<w;j++)M[i*w+j]=M[i*w+j]*u%p;
       for(int j=0;j<2*k;j++)if(j!=i){
         u=p-M[j*w+i];for(int v=i;v<w;v++)M[j*w+v]=(M[j*w+v]+u*M[i*w+v])%p;
       }
     }
     if(!ok)continue;count[1]++;
     for(int i=w-1;i<2*k;i++)if(M[i*w+w-1]!=0)ok=false;
     if(!ok)continue;count[2]++;
     for(int j=k;j<=a;j++)x[j]=M[(j-k)*w+w-1];
     for(int j=0;j<k;j++){
       x[j]=0;for(int i=k;i<=a;i++)x[j]=(x[j]+(p-x[i])*(pow[i*k+j]%p))%p;
     }
     int bits=(1<<p)-2;
     for(int j=0;j<p && bits>0;j++){int d=nm[eval(A,j)],xx=eval(x,j);bits&=mask[xx*p+d];}
     if(bits==0)continue;count[3]++;
     int[] D=norm(A);
     for(int l=1;l<p;l++)if((bits&(1<<l))!=0){
       count[4]++;
       string r=Test(x,D,l);if(r!=null){count[5]++;rows.Add(r);}
     }
   }
   return "K "+k+" S "+s+" counts "+string.Join(",",count)+"\n"+string.Join("\n",rows);
 }
 static void Main(string[] args){
   p=int.Parse(args[0]);if(p!=7&&p!=13)throw new Exception();init();
   for(int k=p==7?1:3;k<=3;k++){
     string[] lines=new string[p+2];int m=k;
     Parallel.For(0,p+2,new ParallelOptions{MaxDegreeOfParallelism=4},j=>{lines[j]=scan(m,j==0?0:j==1?p*p:p+(j-2)*p*p);});
     foreach(string row in lines)Console.WriteLine(row);
   }
 }
}

