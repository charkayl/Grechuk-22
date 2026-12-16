import sympy as s
w,z=s.symbols('w z')
S=27*w**6-144*w**4+72*w**3+144*w**2-96*w+16
# Inner cubic monic, outer quadratic with leading 27
A,B,C,D=s.symbols('A B C D')
expr=s.Poly(27*(w**3+A*w**2+B*w+C)**2+D-S,w)
eq=[expr.nth(i) for i in range(1,7)]
print('quadratic of cubic',s.solve(eq,[A,B,C],dict=True))
# Full equations including constant
print('quadratic of cubic incl constant',s.solve([expr.nth(i) for i in range(7)],[A,B,C,D],dict=True))
E,F,G=s.symbols('E F G')
expr=s.Poly(27*(w**2+A*w+B)**3+E*(w**2+A*w+B)**2+F*(w**2+A*w+B)+G-S,w)
print('cubic of quadratic',s.solve([expr.nth(i) for i in range(7)],[A,B,E,F,G],dict=True))
