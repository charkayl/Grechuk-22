"""Standard-library certificate for M over Q[C,H]. Ascending coefficient order."""
import json
import math
from pathlib import Path

def terms():
    (entry,)=json.loads(Path("reference/PellCriticalFactors.json").read_text())
    rows=entry["terms"]
    d={(i,j):int(a) for i,j,a in rows}
    assert len(rows)==len(d)==385 and all(d.values())
    assert max(i for i,j in d)==28 and max(j for i,j in d)==25
    assert math.gcd(*d.values())==1
    return d


def expand(d):
    lines=["M(C,H) ="]
    for (i,j),a in sorted(d.items(),reverse=True):
        factors=[str(abs(a))]
        for s,n in (("C",i),("H",j)):
            if n:
                factors.append(s if n==1 else f"{s}^{n}")
        lines.append(("+ " if a>0 else "- ")+"*".join(factors))
    Path("M-expanded.txt").write_text("\n".join(lines)+"\n",encoding="ascii")
    # Read the displayed expression back independently of the formatter.
    reconstructed={}
    for line in Path("M-expanded.txt").read_text().splitlines()[1:]:
        coeff,*parts=line[2:].split("*")
        powers=dict(C=0,H=0)
        for part in parts:
            powers[part[0]]=int(part[2:]) if "^" in part else 1
        reconstructed[powers["C"],powers["H"]]=int(coeff)*(1 if line[0]=="+" else -1)
    assert reconstructed==d


def trim(a):
    while a and a[-1]==0:
        a.pop()
    return a


def add(a,b,p,sign=1):
    return trim([((a[i] if i<len(a) else 0)+sign*(b[i] if i<len(b) else 0))%p
                 for i in range(max(len(a),len(b)))])


def mul(a,b,p):
    r=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]=(r[i+j]+x*y)%p
    return trim(r)


def divmodp(a,b,p):
    a=a[:]
    q=[0]*max(0,len(a)-len(b)+1)
    while a and len(a)>=len(b):
        i=len(a)-len(b)
        q[i]=a[-1]*pow(b[-1],-1,p)%p
        for j,x in enumerate(b):
            a[i+j]=(a[i+j]-q[i]*x)%p
        trim(a)
    return trim(q),a


def power(a,k,f,p):
    r=[1]
    while k:
        if k%2:
            r=divmodp(mul(r,a,p),f,p)[1]
        a=divmodp(mul(a,a,p),f,p)[1]
        k//=2
    return r


def bezout(f,g,p):
    a,b=f,g
    s,t=[1],[]
    u,v=[],[1]
    while b:
        q,r=divmodp(a,b,p)
        a,b=b,r
        s,t=t,add(s,mul(q,t,p),p,-1)
        u,v=v,add(u,mul(q,v,p),p,-1)
    assert len(a)==1
    inv=pow(a[0],-1,p)
    s,u=mul([inv],s,p),mul([inv],u,p)
    assert add(mul(s,f,p),mul(u,g,p),p)==[1]
    return s,u


def verify():
    d=terms()
    expand(d)
    p,h=17,13
    f=[sum(v*pow(h,j,p) for (k,j),v in d.items() if k==i)%p for i in range(29)]
    assert f[-1]==16
    x=[0,1]
    t=x
    cert=dict(prime=p,H=h,coefficients=f,checks={})
    for n in range(1,29):
        t=power(t,p,f,p)
        if n in (4,14):
            g=add(t,x,p,-1)
            s,u=bezout(f,g,p)
            cert["checks"][n]={"frobenius":t,"A":s,"B":u}
        if n==28:
            assert t==x
            cert["checks"][n]={"frobenius":t}
    Path("irreducibility-certificate.json").write_text(json.dumps(cert,indent=2)+"\n")
    # Primitivity in C: lc up to a constant is H^9(H-2)^16.
    from math import comb
    lc=[d.get((28,j),0) for j in range(26)]
    assert lc==[0]*9+[lc[-1]*comb(16,i)*(-2)**(16-i) for i in range(17)]
    assert {i:a for (i,j),a in d.items() if j==0}=={1:262144}
    assert sum(a*2**j for (i,j),a in d.items() if i==0)!=0
    print("385 terms; primitive content in Z and Q[H]. H=13 over F_17 retains degree 28.")
    print("Frobenius exponents 4, 14: Bezout equals 1; exponent 28: remainder X. PASS.")

if __name__=="__main__":
    verify()
