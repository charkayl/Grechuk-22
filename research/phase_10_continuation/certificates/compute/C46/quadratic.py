exec(open('compute.py',encoding='utf-8-sig').read().split("print('P0'")[0])
l=s.symbols('l')
coords=[s.cancel(x+(-B/A-a)*y) for x,y in zip(P0,R)]
D=s.factor(s.lcm([s.denom(x) for x in coords]))
nums=[s.cancel(x*D) for x in coords]
res=[s.resultant(D,n,b) for n in nums]
g=s.factor(s.gcd_list(res))
print('resultant gcd factors',[(s.degree(f,a),e) for f,e in s.factor_list(g)[1]],flush=True)
D0=s.factor(D/26)
print('slope polynomial',s.factor(sum(c*l**j for (i,j),c in s.Poly(D0,a,b).terms() if i+2*j==9)),flush=True)
print('slope squarefree',s.gcd(81*l**4-62*l**3+12*l**2-6*l+1,s.diff(81*l**4-62*l**3+12*l**2-6*l+1,l)))
for i in range(4):
 target=(27*a**3-16)**i*(81*a**3+56)**(3-i)
 rem=s.Poly(s.rem(D0.subs(b,l*a*a),target,a),a)
 eq=[c for c in rem.all_coeffs() if c]
 gg=s.factor(s.gcd_list(eq))
 print('i',i,'gcd lambda',gg,'rational roots',s.polys.polytools.ground_roots(gg,l),flush=True)
