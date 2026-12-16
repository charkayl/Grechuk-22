import csv
from math import isqrt
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def valid(p,d,t,r,H):
    if not d%p or not r%p or not H%p or (H*H-r**4-8)%p:return False
    h=pow(-432*d**6,-1,p)
    B=t*(1-h*t**4)%p
    if not B:return False
    C=2*d**3*(1-33*h*t**4-33*h*h*t**8+h**3*t**12)%p
    lam=C*pow(B**2,-1,p)%p
    u=r*r*pow(H,-1,p)%p
    return (lam*lam-1)%p!=0 and (lam-3*u+2*u**3)%p==0 and r*(1-u*lam)%p!=0
def no_witness(p,d):
    # Exhaust all r,H, then all t. Only called on small missing primes.
    pairs=[(r,H) for r in range(1,p) for H in range(1,p) if (H*H-r**4-8)%p==0]
    return not any(valid(p,d,t,r,H) for t in range(p) for r,H in pairs)
def run(path,d):
    rows=list(csv.DictReader(open(path,encoding='utf8')))
    seen=set()
    for row in rows:
        p,dd,t,r,H,B,C,lam,u,l=[int(row[k]) for k in ['p','d','t','r','H','B','C','lambda','u','L']]
        assert dd==d and p not in seen and prime(p)
        assert valid(p,d,t,r,H)
        h=pow(-432*d**6,-1,p)
        assert B==t*(1-h*t**4)%p
        assert C==2*d**3*(1-33*h*t**4-33*h*h*t**8+h**3*t**12)%p
        assert lam==C*pow(B*B,-1,p)%p and u==r*r*pow(H,-1,p)%p and l==r*(1-u*lam)%p
        seen.add(p)
    missing=set(p for p in range(5,30001) if prime(p))-seen
    assert all(no_witness(p,d) for p in missing)
    print(path,'verified',len(seen),'exhaustive missing',sorted(missing))
run('witnesses.csv',-1)
run('witnesses_d4.csv',4)
for row in csv.DictReader(open('extra.csv',encoding='utf8')):
    p,d,t,r,H=(int(row[k]) for k in ['p','d','t','r','H'])
    assert prime(p) and valid(p,d,t,r,H)
print('extra witnesses valid')
