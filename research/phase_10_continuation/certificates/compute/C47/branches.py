exec(open('compute.py',encoding='utf-8-sig').read().split("print('P0'")[0])
coords=[s.cancel(x-B*y/A) for x,y in zip(P0,R)]
core=176*a**9*b+1920*a**7*b**3+2688*a**5*b**5-9*a**4+1536*a**3*b**7-12*a**2*b**2+768*a*b**9-4*b**4
f=s.factor(s.cancel(core.subs(a,t*b)/b**4))
print('D/b^4 at a=tb',f,flush=True)
F=176*t**9+1920*t**7+2688*t**5+1536*t**3+768*t
G=9*t**4+12*t**2+4
print('F',s.factor(F),'G',s.factor(G),'gcd',s.gcd(F,G),flush=True)
print('D/b^4 = d F - G:',s.simplify(f-(b**6*F-G)),flush=True)
for var,other in [(a,b),(b,a)]:
 # shared roots in other variable imply resultant vanishes
 res=[s.factor(s.resultant(core,s.numer(c),other)) for c in coords]
 g=s.factor(s.gcd_list(res))
 print('fixed',var,'resultant gcd',g,flush=True)
 print('rational roots',s.polys.polytools.ground_roots(g,var),flush=True)
print('common gcd core and numerators',s.gcd_list([core]+[s.numer(c) for c in coords]),flush=True)
