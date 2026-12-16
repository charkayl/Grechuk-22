exec(open('compute.py',encoding='utf-8-sig').read().split("print('P0'")[0])
coords=[s.cancel(x-B*y/A) for x,y in zip(P0,R)]
def val(q,p):
 if q==0:return 'inf'
 n,d=map(int,s.fraction(q));v=0
 while n%p==0:n//=p;v+=1
 while d%p==0:d//=p;v-=1
 return v
for aa,bb,den in [(0,1,1),(1,1,1),(1,2,1),(2,1,1),(1,1,2),(1,2,3),(3,1,5),(-2,3,7)]:
 sub={a:s.Rational(aa,den),b:s.Rational(bb,den)}
 if not A.subs(sub):print('undefined',aa,bb,den);continue
 v=[s.factor(c.subs(sub)) for c in coords]
 print('a,b=',sub[a],sub[b],'coords',v,'integral',all(s.denom(x)==1 for x in v),
       'min valuations', {p:min((val(x,p) for x in v if x),default='inf') for p in [2,3,5,7,13]})
