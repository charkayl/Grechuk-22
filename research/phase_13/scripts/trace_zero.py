# Based on X.35 certificates/lead/quartic_reduce.py. Specialize C=-A before elimination.
"""Generic shape equations on the quadratic cone. Input is C10 computed resultant."""
import json, sys, hashlib, os
from pathlib import Path
assert __debug__
import flint
ctx=flint.fmpq_mpoly_ctx.get(('A','C','B','M'))
A,C,B,M=ctx.gens()
C=-A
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
a,b=R[2,2];fn=a+(6-B*B-2*A*C)*b;fd=12*b
a,b=R[2,0];dn=a;dd=2*A*b
a,b=R[0,2]
P=2*C*dn*b-a*dd
a,b=R[1,1]
L=2*B*dn*fd**2*b+12*fn**2*dd*b-a*dd*fd**2

allowed=[A,A-1,A+1,A*A-12*M-1,A*A+12*M-1]
def strip(h,extras=()):
    assert h!=0
    coeff,fs=h.factor()
    g=A*0+1
    rec=g*coeff
    for v,n in fs:
        rec=rec*v**n
        if not any(v==u or v==-u for u in [*allowed,*extras]):g=g*v**n
    assert rec==h and coeff!=0
    return g
for pair in [(2,0),(0,2),(2,2),(1,1)]:
    assert strip(R[pair][1],[M])==1
p,l=strip(P),strip(L)
print('shapes',p.degrees(),l.degrees())
assert p.degrees()[2]==2 and l.degrees()[2]==4
rem=strip(p.resultant(l,'B'))
c,fs=rem.factor()
g=0*A+1
for h,n in fs:
    assert n%2==0
    g*=h**(n//2)
assert c*g*g==rem and c!=0
assert all(not c and not b and not a%2 for a,c,b,m in g.to_dict())
z=sum(x*A**a*(M+flint.fmpq(1,4))**m for (a,c,b,m),x in g.to_dict().items())
assert all((a//2+m)>=6 and int(x.denominator)%3 for (a,c,b,m),x in z.to_dict().items())
h6=[z.to_dict()[(12-2*j,0,0,j)] for j in range(7)]
if h6[0]<0:h6=[-x for x in h6]
assert h6==[131072,2097152,-2097152,-201326592,-1358954496,-3758096384,-4294967296]
points=[(1,0),(1,1),(1,-1),(0,1)]
print('degree 6',h6)
res=[sum(int(x)*t**(6-j)*w**j for j,x in enumerate(h6))%3 for t,w in points]
print('projective residues',res)
assert res==[2,2,2,2]
