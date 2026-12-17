# Based on X.35 certificates/lead/quartic_reduce.py. Use the exact symmetric coefficient polynomials.
"""Generic shape equations on the quadratic cone. Input is C10 computed resultant."""
import json, sys, hashlib, os
from pathlib import Path
assert __debug__
import flint
ctx=flint.fmpq_mpoly_ctx.get(('A','C','B','M'))
A,C,B,M=ctx.gens()
i=(1-A*A)/4;j=(1-C*C)/4; d=i*j-9*M*M
Q=j*(A*B-2)/2+3*M*(C*B-2)/2; V=i*(C*B-2)/2+3*M*(A*B-2)/2
assert i*Q-3*M*V==d*(A*B-2)/2
# rule num/den for symbolic expressions from C10 data; no symbolic eval
import ast
inp=Path(__file__).resolve().parents[1]/'checks/trace_c10.json'
assert hashlib.sha256(inp.read_bytes()).hexdigest()=='ed63644027cccbeae5e44b32db1abe0ebeb1e961a0286a2049cda024dbf3a5df'
data=json.loads(inp.read_text('utf8'))
print('input',hashlib.sha256(inp.read_bytes()).hexdigest(),'flint',flint.__version__,flush=True)
def visit(x):
    if isinstance(x,ast.Name):
        return {'p':(1,i),'w':(M**3,j),'q':(Q,d),'v':(V*M,d),'r':(M,1),'h':(1,1)}[x.id]
    if isinstance(x,ast.Constant):return x.value,1
    if isinstance(x,ast.UnaryOp):
        a,b=visit(x.operand)
        assert isinstance(x.op,ast.USub)
        return -a,b
    if isinstance(x,ast.BinOp):
        a,b=visit(x.left);c,h=visit(x.right)
        if isinstance(x.op,ast.Mult):return a*c,b*h
        if isinstance(x.op,ast.Pow):return a**c, b**c
        if isinstance(x.op,(ast.Add,ast.Sub)):
            if isinstance(x.op,ast.Sub):c=-c
            u=a*h+b*c;v=b*h
            if isinstance(v,int):return u,v
            g=(u+0*A).gcd(v)
            return u/g,v/g
    raise ValueError(x)
R={}
for line in data['general_resultant_terms']:
    ex=ast.parse(line['coefficient'],mode='eval').body
    a,b=visit(ex); a,b=-4*a*i*j,b*M**3
    g=a.gcd(b);R[line['U_degree'],line['V_degree']]=(a/g,b/g)
assert R[3,3][0]==4*R[3,3][1] and R[4,0][0]==(A*A-1)*R[4,0][1] and R[3,1][0]==(2*A*B-4)*R[3,1][1]
a,b=R[2,0]; aa,bb=R[0,2]; v,w=R[2,2]; r,y=R[1,1]
g=(C*a*bb-A*aa*b)/(C-A)
h=12*B*((a*bb-aa*b)/(A-C))*w**2*y+ (v+(6-B*B-2*A*C)*w)**2*b*bb*y -12*r*b*bb*w**2
def sym(poly):
 d=poly.to_dict()
 assert all(d[(c,a,b,m)]==q for (a,c,b,m),q in d.items())
 power=[2+0*A,A]
 for i0 in range(12):power.append(A*power[-1]-C*power[-2])
 return sum(q*C**c*B**b*(M+flint.fmpq(1,4))**m*(power[a-c] if a>c else 1) for (a,c,b,m),q in d.items() if a>=c)
def reduce(z,den=False):
    u,fs=z.factor()
    assert u!=0
    r=0*A+u
    kept=[]
    for v,n in fs:
        r*=v**n
        if not any(v==a or v==-a for a in [A-1,A+1,C-1,C+1,M,16*d]):
            assert n==1
            kept.append(v)
    assert r==z and len(kept)==int(not den)
    if kept:return sym(kept[0])
for t in [b,bb,w,y]:reduce(t,True)
G,H=reduce(g),reduce(h)
def shift(z):
 return sum(q*A**a*(C+A**2/4)**c*(B+A)**b*(M-A**2/16)**m for (a,c,b,m),q in z.to_dict().items())
g,h=shift(G),shift(H)
from itertools import product
def form(poly,deg):
    d=poly.to_dict()
    assert all(c+b+m>=deg and int(q.denominator)%3 for (a,c,b,m),q in d.items())
    return {(c,b,m):int(q.numerator)*pow(int(q.denominator),-1,3)%3 for (a,c,b,m),q in d.items() if a==0 and c+b+m==deg and int(q.numerator)%3}
forms=[form(g,3),form(h-6*(A**2-4)**2*g,4)]
print(forms)
for x,y,z in product(range(3),repeat=3):
    if (x,y,z)==(0,0,0): continue
    assert any(sum(q*x**a*y**b*z**c for (a,b,c),q in f.items())%3 for f in forms)
print('no common direction among 26 nonzero vectors')
