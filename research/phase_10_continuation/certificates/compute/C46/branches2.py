exec(open('compute.py',encoding='utf-8-sig').read().split("print('P0'")[0])
lam=s.cancel(-B/A-a)
coords=[s.cancel(x+lam*y) for x,y in zip(P0,R)]
dens=[s.denom(x) for x in coords]
nums=[s.numer(x) for x in coords]
D=dens[0]
for d in dens[1:]:D=s.gcd(D,d)
print('common denominator',s.factor(D),flush=True)
nums=[s.cancel(x*D) for x in coords]
nums=[s.factor(x) for x in nums]
print('generic gcd D and nums over Q(a)[b]',__import__('functools').reduce(lambda u,v:u.gcd(v),[s.Poly(D,b,domain='QQ(a)')]+[s.Poly(n,b,domain='QQ(a)') for n in nums]),flush=True)
res=[s.factor(s.resultant(D,n,b)) for n in nums]
print('resultant gcd in a',s.factor(s.gcd_list(res)),flush=True)
print('resultants factors',*[s.factor(x) for x in res],sep='\n',flush=True)
print('slope quartic',s.factor(81*t**4-62*t**3+12*t**2-6*t+1))

