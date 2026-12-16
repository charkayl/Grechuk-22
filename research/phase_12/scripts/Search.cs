using System;
using System.IO;
using System.Collections.Generic;
using System.Threading.Tasks;

public static class GrechXII {
    static readonly ulong[] Bases={2,3,5,7,11,13,17,19,23,29,31,37};
    static ulong Mul(ulong a,ulong b,ulong n)=>(ulong)((UInt128)a*b%n);
    static bool Prime(ulong n){
        if(n<2)return false;
        foreach(ulong a in Bases) if(n%a==0)return n==a;
        ulong d=n-1; int s=0;while(d%2==0){s++;d/=2;}
        foreach(ulong a in Bases){
            ulong v=1,b=a;
            for(ulong t=d;t>0;t>>=1){if(t%2==1)v=Mul(b,v,n);b=Mul(b,b,n);}
            if(v==1 || v==n-1)continue;
            for(int j=1;j<s && v!=n-1;j++)v=Mul(v,v,n);
            if(v!=n-1)return false;
        }return true;
    }
    static ulong Gcd(ulong a,ulong b){while(b!=0){ulong t=a%b;a=b;b=t;}return a;}
    static ulong Rho(ulong n){
        if(n%2==0)return 2;
        for(ulong c=1;c<60;c++){
            ulong y=2;int r=1;
            while(r<262144){
                ulong a=y;
                for(int i=0;i<r;i++)y=(Mul(y,y,n)+c)%n;
                bool fail=false;
                for(int j=0;j<r;j+=80){
                    ulong prod=1;
                    for(int k=0;k<80 && j+k<r;k++){
                        y=(Mul(y,y,n)+c)%n;
                        prod=Mul(prod,(a>y?a-y:y-a),n);
                    }
                    ulong g=Gcd(prod,n);
                    if(g==n){fail=true;break;}
                    if(g>1)return g;
                }
                if(fail)break;
                r*=2;
            }
        }
        for(ulong i=3;i<=n/i;i+=2)if(n%i==0)return i;
        throw new Exception("unexpected prime");
    }
    static void Split(ulong n,List<ulong> f){
        if(n==1)return;
        if(Prime(n)){f.Add(n);return;}
        ulong p=Rho(n); Split(p,f);Split(n/p,f);
    }
    static void Divs(List<ulong> f,int i,ulong d,ulong n,bool neg,long x,StreamWriter w,long[] counts){
        if(d>n/d)return;
        if(i<f.Count){
            int j=i+1; while(j<f.Count && f[i]==f[j])j++;
            for(int k=i;k<=j;k++){
                Divs(f,j,d,n,neg,x,w,counts);
                if(k<j)d=checked(d*f[i]);
            }return;
        }
        counts[1]++;
        ulong l=n/d;
        ulong s=neg?l-d:l+d;
        int r=(int)(s&15);
        if(r!=0 && r!=1 && r!=4 && r!=9)return;
        counts[2]++;
        ulong t=(ulong)Math.Sqrt(s);
        while(t*t>s)t--;while((t+1)*(t+1)<=s)t++;
        if(t*t!=s)return;
        long u=neg?-(long)d:(long)d;
        counts[3]++;
        w.WriteLine($"{x},{t},{u},{l},{string.Join('*',f)}");
    }
    public static void Run(int T, int cores,string root){
        if(T<1 || T>38)throw new ArgumentOutOfRangeException();
        int N=T*T*T*T, block=65536, nb=2*N/block+1;
        var roots=new List<(int p,int r)>();
        const int P=20000;
        bool[] mark=new bool[P+1];
        for(int p=2;p<=P;p++)if(!mark[p]){
            for(int i=2*p;i<=P;i+=p)mark[i]=true;
            for(long r=0;r<p;r++)if((r*r*r-2)%p==0)roots.Add((p,(int)r));
        }
        Directory.CreateDirectory(root);
        var tally=new long[nb][];
        Parallel.For(0,nb,new ParallelOptions{MaxDegreeOfParallelism=cores},ib=>{
            int lo=-N+ib*block, len=Math.Min(block,N-lo+1);
            var rem=new ulong[len];var small=new List<ulong>[len];var counts=new long[4];
            for(int i=0;i<len;i++){
                long a=lo+i;
                rem[i]=(ulong)Math.Abs(checked(a*a*a-2));small[i]=new List<ulong>(6);
            }
            foreach(var pair in roots){
                int p=pair.p;
                for(int i=((pair.r-lo)%p+p)%p;i<len;i+=p){
                    while(rem[i]%(ulong)p==0){small[i].Add((ulong)p);rem[i]/=(ulong)p;}
                }
            }
            using(var w=new StreamWriter(Path.Combine(root,ib+".part"))){
                for(int i=0;i<len;i++){
                    long a=lo+i;ulong n=(ulong)Math.Abs(a*a*a-2);
                    var f=small[i];ulong b=rem[i];
                    if(b>1 && b<(ulong)P*P)f.Add(b);else Split(b,f);
                    f.Sort();ulong v=1;foreach(ulong p in f)v=checked(v*p);
                    if(n!=v)throw new Exception("factorization mismatch");
                    counts[0]++; Divs(f,0,1,n,a<=1,a,w,counts);
                }
            }
            tally[ib]=counts;Console.WriteLine($"[{ib+1}/{nb}] x={lo}..{lo+len-1} orbits={counts[3]}");
        });
        using(var w=new StreamWriter(Path.Combine(root,"orbits.csv")))
        using(var s=new StreamWriter(Path.Combine(root,"blocks.csv"))){
            w.WriteLine("x,y,u,v,factors");s.WriteLine("min_x,x_count,pairs,mod16,orbits");
            for(int i=0;i<nb;i++){
                string file=Path.Combine(root,i+".part");
                w.Write(File.ReadAllText(file));File.Delete(file);
                s.WriteLine((-N+i*block)+","+string.Join(',',tally[i]));
            }
        }
    }
}
