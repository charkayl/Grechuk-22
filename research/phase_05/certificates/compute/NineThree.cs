using System;
using System.Collections.Generic;
class NineThree {
 const int P=13; static int[] iv=new int[P]; static int[,] allow=new int[P,P];
 static int Add(int a,int b){return (a+b)%P;} static int Sub(int a,int b){return (a-b+P)%P;} static int Neg(int a){return (P-a)%P;}
 static int Pow(int a,int n){int r=1;for(;n>0;n>>=1,a=a*a%P)if((n&1)!=0)r=r*a%P;return r;}
 static int[] Trim(int[] a){int n=a.Length;while(n>0&&a[n-1]==0)n--;if(n==a.Length)return a;int[]r=new int[n];Array.Copy(a,r,n);return r;}
 static int[] AddP(int[]a,int[]b){int[]r=new int[Math.Max(a.Length,b.Length)];for(int i=0;i<r.Length;i++)r[i]=Add(i<a.Length?a[i]:0,i<b.Length?b[i]:0);return Trim(r);}
 static int[] Scale(int[]a,int c){int[]r=(int[])a.Clone();for(int i=0;i<r.Length;i++)r[i]=r[i]*c%P;return Trim(r);}
 static int[] Mul(int[]a,int[]b){if(a.Length==0||b.Length==0)return new int[0];int[]r=new int[a.Length+b.Length-1];for(int i=0;i<a.Length;i++)for(int j=0;j<b.Length;j++)r[i+j]=(r[i+j]+a[i]*b[j])%P;return Trim(r);}
 static int[] PowP(int[]a,int n){int[]r={1};for(int i=0;i<n;i++)r=Mul(r,a);return r;}
 static int[] DivExact(int[]a,int[]b){a=(int[])a.Clone();if(b.Length==0)return null;int da=a.Length-1,db=b.Length-1;if(da<db)return a.Length==0?new int[0]:null;int[]q=new int[da-db+1];for(int k=da-db;k>=0;k--){int c=a[k+db]*iv[b[db]]%P;q[k]=c;for(int j=0;j<=db;j++)a[j+k]=Sub(a[j+k],c*b[j]%P);}for(int i=0;i<a.Length;i++)if(a[i]!=0)return null;return Trim(q);}
 static int[] SqrtPoly(int[]f){f=Trim(f);if(f.Length==0)return new int[0];int d=f.Length-1;if(d%2!=0)return null;int m=d/2,lead=-1;for(int r=0;r<P;r++)if(r*r%P==f[d]){lead=r;break;}if(lead<0)return null;int[]q=new int[m+1];q[m]=lead;for(int i=m-1;i>=0;i--){int t=f[m+i];for(int j=i+1;j<m;j++){int k=m+i-j;t=Sub(t,q[j]*q[k]%P);}q[i]=t*iv[2*lead%P]%P;}int[]s=Mul(q,q);if(s.Length!=f.Length)return null;for(int i=0;i<f.Length;i++)if(f[i]!=s[i])return null;return q;}
 static int Eval(int[]f,int t){int r=0;for(int i=f.Length-1;i>=0;i--)r=(r*t+f[i])%P;return r;}
 static void Init(){for(int a=1;a<P;a++)for(int b=1;b<P;b++)if(a*b%P==1)iv[a]=b;for(int h=0;h<P;h++)for(int d=1;d<P;d++){int mask=0;for(int l=1;l<P;l++){int v=Sub(h*iv[l]%P,l*d%P);bool sq=false;for(int y=0;y<P;y++)if(y*y%P==v){sq=true;break;}if(sq)mask|=1<<l;}allow[h,d]=mask;}}
 static string Run(){long qtested=0,maskpass=0,lambdatested=0,hits=0;var lines=new List<string>();
  var pairs=new List<int[]>();for(int c=0;c<P;c++)pairs.Add(new int[]{1,c});pairs.Add(new int[]{0,1});
  foreach(int[]bc in pairs){int b=bc[0],c=bc[1];int den=Sub(Pow(b,3),2*Pow(c,3)%P);if(den==0)throw new Exception("unexpected zero b^3-2c^3");
   int[] r={4*b*c%P*c%P*iv[den]%P,b*b%P*iv[den]%P,Neg(c*iv[den]%P)};
   int[] pp={Neg((2*Pow(b,3)+4*Pow(c,3))%P),Neg(6*b*c%P),0,1};
   int[] u=DivExact(AddP(new int[]{2},Scale(PowP(r,3),P-1)),pp);if(u==null)throw new Exception("P not divide 2-r^3");
   int[] pv=new int[P];for(int t=0;t<P;t++){pv[t]=Eval(pp,t);if(pv[t]==0)throw new Exception("P has F13 root");}
   for(int q4=1;q4<P;q4++)for(int code=0;code<13*13*13*13;code++){int n=code,q0=n%13;n/=13;int q1=n%13;n/=13;int q2=n%13;n/=13;int q3=n%13;qtested++;
    int[]q={q0,q1,q2,q3,q4};int[] h=AddP(u,Scale(AddP(AddP(Scale(Mul(PowP(r,2),q),3),Scale(Mul(Mul(r,pp),PowP(q,2)),3)),Mul(PowP(pp,2),PowP(q,3))),P-1));
    int mask=0x1ffe;for(int t=0;t<P&&mask!=0;t++)mask &= allow[Eval(h,t),pv[t]];if(mask==0)continue;maskpass++;
    for(int l=1;l<P;l++)if((mask&(1<<l))!=0){lambdatested++;int[] y2=AddP(Scale(h,iv[l]),Scale(pp,Neg(l)));int[] y=SqrtPoly(y2);if(y!=null&&y.Length==10){hits++;lines.Add("HIT b="+b+" c="+c+" lambda="+l+" q="+String.Join(",",q)+" y="+String.Join(",",y));}}
   }
  }
  lines.Insert(0,"CASE 7,9,3 [b:c] in P1(F13) q deg4 all leading coeffs: q="+qtested+" pointmask="+maskpass+" lambda="+lambdatested+" exact-square-hits="+hits);return String.Join(Environment.NewLine,lines);
 }
 static void Main(){Init();Console.WriteLine(Run());}
}


