// Exact enumeration with a fixed pair of poles. No input tables or external packages.
using System;
using System.Collections.Generic;

class PoleSieve
{
    const int p = 13, q = 2197;
    static short[][] add = new short[q][], mul = new short[q][];
    static int[] neg = new int[q], inv = new int[q], cube = new int[p];
    static bool[] square = new bool[p];
    static int[,] basis = new int[p,p];

    static int Mod(int v) { v %= p; return v < 0 ? v+p : v; }
    static int Eval(int[] f, int t)
    {
        int v = 0;
        for (int i=f.Length-1; i>=0; --i) v = (t*v+f[i])%p;
        return v;
    }
    static int[] Product(int[] a, int[] b)
    {
        int[] c = new int[a.Length+b.Length-1];
        for (int i=0;i<a.Length;++i) for(int j=0;j<b.Length;++j)
            c[i+j] = (c[i+j]+a[i]*b[j])%p;
        return c;
    }
    static void Initialize()
    {
        for(int i=0;i<q;i++) {
            int a=i%p,b=i/p%p,c=i/(p*p);
            add[i]=new short[q]; mul[i]=new short[q];
            neg[i]=Mod(-a)+p*Mod(-b)+p*p*Mod(-c);
            for(int j=0;j<q;j++) {
                int d=j%p,e=j/p%p,f=j/(p*p);
                add[i][j]=(short)((a+d)%p+p*((b+e)%p)+p*p*((c+f)%p));
                int w=(a*d+2*b*f+2*c*e)%p+p*((a*e+b*d+2*c*f)%p)+p*p*((a*f+b*e+c*d)%p);
                mul[i][j]=(short)w;
                if(w==1) inv[i]=j;
            }
        }
        for(int t=0;t<p;t++) {
            cube[t]=t*t*t%p; square[t*t%p]=true;
            int[] line={1}; int den=1;
            for(int i=0;i<p;i++) if(i!=t) {
                line=Product(line,new int[]{Mod(-i),1}); den=Mod(den*(t-i));
            }
            for(int i=0;i<p;i++) basis[t,i]=line[i]*inv[den]%p;
        }
    }
    static void MarkOrbit(bool[] seen,int h,int b,int c)
    {
        seen[b*q+c]=true; seen[neg[b]*q+c]=true;
        for(int a=0;a<p;++a) {
            if(Mod(a*a-h)==0) continue;
            int den=add[add[c][neg[mul[a][b]]]][a*a%p];
            if(den==0) throw new Exception("rational root");
            int e=add[mul[Mod(a*a+h)][b]][neg[mul[2*a%p][add[c][h]]]];
            int f=add[add[mul[a*a%p][c]][neg[mul[a*h%p][b]]]][h*h%p];
            e=mul[e][inv[den]]; f=mul[f][inv[den]];
            seen[e*q+f]=true; seen[neg[e]*q+f]=true;
        }
    }
    static void SplitColumn(int[,] m,int j,int r,int s)
    {
        for(int i=0;i<3;++i) {m[i,j]=r%p; m[3+i,j]=s%p;r/=p;s/=p;}
    }
    static bool Remainders(int h,int b,int c,int[] x,int[] z)
    {
        int[,] m=new int[6,8];
        int r=1,s=0, wr=0,ws=0;
        int[] w={Mod(-h*h*h),0,Mod(3*h*h),0,Mod(-3*h),0,1};
        for(int j=0;j<=6;++j) {
            wr=add[wr][mul[w[j]][r]]; ws=add[ws][mul[w[j]][s]];
            if(j<6) SplitColumn(m,j,r,s);
            else SplitColumn(m,7,neg[r],neg[s]);
            int nr=neg[mul[c][s]]; s=add[r][neg[mul[b][s]]]; r=nr;
        }
        SplitColumn(m,6,mul[p][wr],mul[p][ws]); // theta = p in the base-p encoding
        for(int j=0;j<6;++j) {
            int pivot=j;
            while(pivot<6 && m[pivot,j]==0) ++pivot;
            if(pivot==6) return false;
            for(int i=j;i<8;i++) {int tmp=m[j,i];m[j,i]=m[pivot,i];m[pivot,i]=tmp;}
            int v=inv[m[j,j]];
            for(int i=j;i<8;i++) m[j,i]=m[j,i]*v%p;
            for(int l=0;l<6;l++) if(l!=j) {
                v=m[l,j];
                for(int i=j;i<8;i++) m[l,i]=Mod(m[l,i]-v*m[j,i]);
            }
        }
        for(int i=0;i<6;i++) {x[i]=m[i,6];z[i]=m[i,7];}
        x[6]=0;z[6]=1;return true;
    }
    static int Remainder(int[] f,int h,int parity)
    {
        int v=0;
        for(int i=parity==0?6:5;i>=0;i-=2) v=(v*h+f[i])%p;
        return v;
    }
    static int[] SquareRoot(int[] values)
    {
        int[] f=new int[13],a=new int[7];
        for(int t=0;t<p;t++) for(int i=0;i<p;i++) f[i]=(f[i]+values[t]*basis[t,i])%p;
        int d=12; while(d>=0 && f[d]==0)--d;
        if(d<0)return a;
        if(d%2!=0 || !square[f[d]])return null;
        int n=d/2;
        for(int v=1;v<p;v++)if(v*v%p==f[d]) {a[n]=v;break;}
        int den=inv[2*a[n]%p];
        for(int j=n-1;j>=0;j--) {
            int total=0;
            for(int i=j+1;i<n;i++) total+=a[i]*a[n+j-i];
            a[j]=Mod((f[n+j]-total)*den);
        }
        int[] check=Product(a,a);
        for(int i=0;i<13;i++)if(check[i]!=f[i])return null;
        return a;
    }
    static void Search(int h)
    {
        bool[] seen=new bool[q*q];
        for(int b=0;b<q;b++)for(int t=0;t<p;t++)
            seen[b*q+neg[add[mul[b][t]][t*t%p]]]=true;
        int reps=0, crt=0, ends=0,hits=0;
        int[] c=new int[7],x0=new int[7],cv=new int[p],xv=new int[p],wv=new int[p],vals=new int[p];
        int[] w={Mod(-h*h*h),0,Mod(3*h*h),0,Mod(-3*h),0,1};
        for(int t=0;t<p;t++)wv[t]=Eval(w,t);
        for(int code=0;code<q*q;code++) {
            if(seen[code])continue;
            int b=code/q,l=code%q;
            MarkOrbit(seen,h,b,l);++reps;
            if(!Remainders(h,b,l,x0,c))continue;
            ++crt;
            int ce=Remainder(c,h,0),co=Remainder(c,h,1),xe=Remainder(x0,h,0),xo=Remainder(x0,h,1);
            if(ce==0 && co==0)throw new Exception("pole in Z");
            if(Mod(ce*xo-co*xe)!=0)continue;
            ++ends;
            int gamma=ce!=0 ? xe*inv[ce]%p : xo*inv[co]%p;
            for(int t=0;t<p;t++) {cv[t]=Eval(c,t);xv[t]=Eval(x0,t);}
            for(int k=1;k<p;k++) if(square[k]==square[h])for(int rho=1;rho<p;rho++) {
                int u=Mod(-rho*inv[k]-gamma);
                if(!square[Mod((2-cube[u])*inv[rho]-rho)])continue;
                bool ok=true;
                for(int t=0;t<p;t++) {
                    int x=(xv[t]+u*cv[t])%p,z=rho*cv[t]%p;
                    vals[t]=Mod((2*cube[wv[t]]-cube[x])*inv[z]-z*wv[t]);
                    if(!square[vals[t]]) {ok=false;break;}
                }
                if(!ok)continue;
                int[] y=SquareRoot(vals);
                if(y==null)continue;
                int[] xx=new int[7],zz=new int[7];
                for(int i=0;i<7;i++){xx[i]=(x0[i]+u*c[i])%p;zz[i]=rho*c[i]%p;}
                int[] c3=Product(xx,Product(xx,xx)), y2z=Product(zz,Product(y,y));
                int[] z2w=Product(w,Product(zz,zz)),w3=Product(w,Product(w,w));
                for(int i=0;i<19;i++)if(Mod(c3[i]+y2z[i]+z2w[i]-2*w3[i])!=0)
                    throw new Exception("coefficient mismatch");
                Console.WriteLine("MAP {0} {1} {2} {3} {4}",h,k,String.Join(",",xx),String.Join(",",y),String.Join(",",zz));
                ++hits;
            }
        }
        Console.WriteLine("COUNT h={0} orbits={1} crt={2} ends={3} maps={4}",h,reps,crt,ends,hits);
    }
    static void Main() {Initialize();Search(1);Search(2);}
}
