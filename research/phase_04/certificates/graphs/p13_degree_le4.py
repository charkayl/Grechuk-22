from itertools import product

def trim(a):
    while a and a[-1]==0: a.pop()
    return a

def add(a,b,p):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]=(c[i]+x)%p
    for i,x in enumerate(b): c[i]=(c[i]+x)%p
    return trim(c)

def mul(a,b,p):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def power(a,n,p):
    z=[1]
    while n:
        if n&1:z=mul(z,a,p)
        a=mul(a,a,p);n//=2
    return z

def D_of(f,p):
    c=power(f,3,p)
    d=[0]*max(5,len(c))
    for i,x in enumerate(c):d[i]=(-4*x)%p
    d[4]=(d[4]+1)%p; d[0]=(d[0]+8)%p
    return trim(d)

def divmodp(a,b,p):
    a=a[:]; q=[0]*max(0,len(a)-len(b)+1)
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b) and a:
        k=len(a)-len(b); x=a[-1]*inv%p;q[k]=x
        for i,y in enumerate(b):a[k+i]=(a[k+i]-x*y)%p
        trim(a)
    return trim(q),a

def gcd(a,b,p):
    while b:a,b=b,divmodp(a,b,p)[1]
    if a:
        z=pow(a[-1],-1,p);a=[x*z%p for x in a]
    return a

def deriv(a,p):return trim([(i*a[i])%p for i in range(1,len(a))])

def squarefree_odd_degree(D,p):
    # Compute sum degrees of irreducible factors whose multiplicity in D is odd.
    # Yun-style layers, with p-th root recursion for the derivative-zero case.
    if len(D)<=1:return 0
    if not deriv(D,p):
        # all exponents divisible by p; over F_p coefficients are also pth powers
        root=[D[i] for i in range(0,len(D),p) if D[i]]
        return squarefree_odd_degree(trim(root),p)
    c=gcd(D,deriv(D,p),p)
    w=divmodp(D,c,p)[0]
    i=1; total=0
    while len(w)>1:
        y=gcd(w,c,p)
        z=divmodp(w,y,p)[0]
        if len(z)>1 and i%2: total+=len(z)-1
        w=y
        c=divmodp(c,y,p)[0]
        i+=1
    if len(c)>1:
        # remaining multiplicities all divisible by p; recursively peel pth powers
        root=[c[j] for j in range(0,len(c),p) if c[j]]
        total+=squarefree_odd_degree(trim(root),p) # p odd, parity preserved
    return total

def has_square_value(D,p):
    squares={x*x%p for x in range(p)}
    v=0
    for t in range(p):
        y=0
        for x in reversed(D):y=(y*t+x)%p
        if y in squares:return True
    return False

def fmt(a):return '['+','.join(map(str,a))+']' if a else '[]'

def run(p):
    lines=[]; total=0
    survivors=[]; dist={}
    for degree in range(5):
        lo=1 if degree==0 else p**degree*(p-1)
        # canonical representation: zero polynomial assigned degree group 0; nonzero exact degree
        fs=[()] if degree==0 else []
        if degree==0:
            fs += [(a,) for a in range(1,p)]
        else:
            for coeffs in product(range(p),repeat=degree):
                for lead in range(1,p):fs.append(coeffs+(lead,))
        groupcount=0; groupkeep=[]
        for tup in fs:
            f=list(tup); D=D_of(f,p); r=squarefree_odd_degree(D,p)
            if r<=2:
                row=(degree,f,r,len(D)-1,has_square_value(D,p))
                groupkeep.append(row);survivors.append(row)
        total+=len(fs);dist[degree]=len(groupkeep)
        lines.append(f'DEGREE {degree}: checked={len(fs)} survivors={len(groupkeep)}')
        for d,f,r,dd,sq in groupkeep:lines.append(f'f={fmt(f)} r={r} degD={dd} square_value={int(sq)}')
    print(f'FIELD p={p} checked={total} expected={p**5} survivors={len(survivors)} distribution={dist}')
    print('\n'.join(lines))

if __name__ == "__main__":
    run(13)

