import csv
from math import isqrt
def primes(n):
    a=bytearray(b'\1')*(n+1);a[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if a[i]:a[i*i:n+1:i]=b'\0'*(((n-i*i)//i)+1)
    return [i for i in range(5,n+1) if a[i]]
def sqrt(a,p):
    a%=p
    if a==0:return 0
    if pow(a,(p-1)//2,p)!=1:return None
    if p%4==3:return pow(a,(p+1)//4,p)
    q=p-1;s=0
    while q%2==0:q//=2;s+=1
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    c=pow(z,q,p);x=pow(a,(q+1)//2,p);t=pow(a,q,p);m=s
    while t!=1:
        i=1;b=t*t%p
        while b!=1:b=b*b%p;i+=1
        b=pow(c,1<<(m-i-1),p)
        x=x*b%p;t=t*b*b%p;c=b*b%p;m=i
    assert x*x%p==a
    return x
def search(p,d):
    h=-pow(432*pow(d,6,p)%p,-1,p)%p
    def rtable(stop,start=1):
        out={}
        for r in range(start,stop):
            H=sqrt((pow(r,4,p)+8)%p,p)
            if H is None or H==0:continue
            for h0 in (H,(-H)%p):
                u=r*r*pow(h0,-1,p)%p
                lam=(3*u-2*pow(u,3,p))%p
                l=r*(1-u*lam)%p
                if l:out.setdefault(lam,(r,h0,u,l))
        return out
    def scan(tab,lo,hi):
        for t in range(lo,hi):
            t4=pow(t,4,p)
            B=t*(1-h*t4)%p
            if not B:continue
            C=2*pow(d,3,p)*(1-33*h*t4-33*h*h*t4*t4+pow(h,3,p)*pow(t,12,p))%p
            lam=C*pow(B*B%p,-1,p)%p
            if lam*lam%p==1:continue
            if lam in tab:
                r,H,u,l=tab[lam]
                return (p,d,t,r,H,B,C,lam,u,l)
    small=min(p,257)
    tab=rtable(small)
    ans=scan(tab,1,small)
    if ans:return ans
    tab.update({k:v for k,v in rtable(p,small).items() if k not in tab})
    return scan(tab,1,p)
def main():
    ps=primes(30000);missing=[]
    with open('witnesses.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow('p d t r H B C lambda u L'.split())
        for p in ps:
            ans=search(p,-1)
            if ans:w.writerow(ans)
            else:missing.append(p)
    with open('missing.txt','w',encoding='utf8') as f:
        for p in missing:f.write(str(p)+'\n')
    print('primes',len(ps),'witnesses',len(ps)-len(missing),'missing',missing)
if __name__=='__main__':main()
