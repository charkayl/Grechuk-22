from compute import G,T,add,triple,valuation
P=13
def plus(a,b):
    if a is None:return b
    if b is None:return a
    x,y=a;u,v=b
    if x==u and (y+v)%P==0:return None
    s=((3*x*x-2)*pow(2*y,-1,P) if a==b else (v-y)*pow(u-x,-1,P))%P
    z=(s*s-x-u)%P
    return z,(s*(x-z)-y)%P
def reduce(Q):
    if Q is None or Q[0].denominator%P==0:return None
    return tuple(int(v.numerator)*pow(v.denominator,-1,P)%P for v in Q)
def main():
    g=(12,12); t=(0,0)
    multiples=[None]
    q=g
    while q is not None:
        multiples.append(q);q=plus(q,g)
    h=len(multiples)
    Q=None
    for _ in range(h):Q=add(Q,G)
    D=-valuation(Q[0],13)//2
    print('order',h,'D',D)
    first=None
    for n in range(1,251):
      k=3*n
      for s in range(2):
        red=plus(multiples[k%h],t if s else None)
        if red is None or red==t:
            assert (2*k)%h==0
            v=2*(D+valuation_int(2*k//h,13))
            if red is None:v=-v
        else:v=0
        if n<=12:
            q=None
            for _ in range(n):q=add(q,G)
            exact=triple(add(q,T) if s else q)[0]
            assert valuation(exact,13)==v,(n,s,v,valuation(exact,13))
        if v%3==0:
            if first is None:first=(n,s,v)
            print('PASS',n,'G+T' if s else 'G',v)
    print('first',first)
def valuation_int(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v
if __name__=='__main__':main()
