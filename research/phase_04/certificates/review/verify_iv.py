"""Reproduce the independent IV and dyadic/triadic checks with Python 3.12.

Run from this directory: python -B verify_iv.py
Packaged paths point to the inputs copied for Phase IV. No third-party packages.
"""

import json
from pathlib import Path
from collections import defaultdict
from math import comb,isqrt
from fractions import Fraction
data=Path(__file__).resolve().parent.parent/'inputs'
M=[(i,j,int(a)) for i,j,a in json.loads((data/'PellCriticalFactors.json').read_text())[0]['terms']]
U=[(i,j,int(a)) for i,j,a in json.loads((data/'PellUniversalFactors.json').read_text())[1]['terms']]
def exp_at(terms,h,d):
    out=defaultdict(int)
    for i,j,a in terms:
        for n in range(j+1): out[d-i,n]+=a*comb(j,n)*h**(j-n)
    return [(i,j,c) for (i,j),c in out.items() if c]
def hull(terms):
    cols={}
    for i,j,a in terms:
        if i not in cols or j<cols[i][0]: cols[i]=j,a
    out=[]
    for i,(j,a) in sorted(cols.items()):
        while len(out)>1 and (out[-1][1]-out[-2][1])*(i-out[-1][0]) >= (j-out[-1][1])*(out[-1][0]-out[-2][0]):
            out.pop()
        out.append((i,j,a))
    return out
def remove_good(n):
    n=abs(n)
    for p in (2,3,13):
        while n%p==0:
            n//=p
    return n
def polynomial(terms):
    out=defaultdict(int)
    for i,j,a in terms:
        out[i]+=a
    return [out[i] for i in range(max(out)+1)]
def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out
def diff(a,b):
    a=a+[0]*max(0,len(b)-len(a));b=b+[0]*max(0,len(a)-len(b))
    return [x-y for x,y in zip(a,b)]
for key,terms in [('M H=0',M),('M H=infty',[(i,25-j,a) for i,j,a in M]),('M H=2',exp_at(M,2,28)),('U H=2',exp_at(U,2,0))]:
    edge=hull(terms)
    print(key,edge)
    print('outside 2,3,13 in vertices:', [remove_good(a) for i,j,a in edge])
    for (i,j,a),(r,s,b) in zip(edge,edge[1:]):
        line=[(u,v,c) for u,v,c in terms if (u-i)*(s-j)==(v-j)*(r-i)]
        print(Fraction(j-s,r-i),sorted(line))
    if key=='M H=2':
        selected=[(i,j,n) for i,j,n in terms if i+j==16]
F12=[11613591568384,-56727928045568,42333345153024,-8449811283968,-214496706560,670266556416,-81867571200,22981902336,1348005888,56125440,36270720,3009312,59049]
A=[-3407872,8323072,-1159168,276480,-4032,6192,243]
B=[0,3407872,-622592,245760,-24576,-192]
assert F12==diff(mul(A,A),[3*x for x in mul(B,B)])
print('M H=2 edge scale', [Fraction(n,mul(F12,[52,20,1])[i]) for i,j,n in sorted(selected)])
def det(mat):
    mat=[r[:] for r in mat];sign=1;div=1
    for i in range(len(mat)-1):
        piv=next((k for k in range(i,len(mat)) if mat[k][i]),None)
        if piv is None:return 0
        if piv!=i: mat[i],mat[piv]=mat[piv],mat[i];sign*=-1
        for k in range(i+1,len(mat)):
            for j in range(i+1,len(mat)):
                mat[k][j],r=divmod(mat[i][i]*mat[k][j]-mat[k][i]*mat[i][j],div)
                assert r==0
        div=mat[i][i]
    return sign*mat[-1][-1]
mat=[[0]*i+A[::-1]+[0]*(4-i) for i in range(5)]+[[0]*i+B[::-1]+[0]*(5-i) for i in range(6)]
res=det(mat)
assert res==-2**126*3**5*13**2*53*317*925371817751
assert all(925371817751%p for p in range(2,isqrt(925371817751)+1))
print('resultant, certified trial prime',res,925371817751%12)
for p in [5,53,317]:
    def val(a,x): return sum(c*pow(x,i,p) for i,c in enumerate(a))%p
    print('roots A and B',p,[x for x in range(p) if not val(A,x) and not val(B,x)])

import ast
from itertools import product
class Poly(dict):
    def __add__(self,other):
        if isinstance(other,int):other=Poly({(0,0,0):other})
        out=Poly(self)
        for e,a in other.items():
            out[e]=out.get(e,0)+a
            if not out[e]: del out[e]
        return out
    __radd__=__add__
    def __neg__(self):
        return Poly({e:-a for e,a in self.items()})
    def __sub__(self,other):
        return self+(-other)
    def __rsub__(self,other):
        return (-self)+other
    def __mul__(self,other):
        if isinstance(other,int):
            return Poly({e:a*other for e,a in self.items() if a*other})
        out=defaultdict(int)
        for (i,j,k),a in self.items():
            for (r,s,t),b in other.items():out[i+r,j+s,k+t]+=a*b
        return Poly({e:a for e,a in out.items() if a})
    __rmul__=__mul__
    def __pow__(self,n):
        out=Poly({(0,0,0):1})
        for _ in range(n):out*=self
        return out
e_names={name:Poly({e:1}) for name,e in [('c',(1,0,0)),('y',(0,1,0)),('h',(0,0,1))]}
etr=ast.parse((data/'ee.txt').read_text().strip().replace('^','**'),mode='eval')
assert all(isinstance(n,(ast.Expression,ast.BinOp,ast.Pow,ast.Add,ast.Sub,ast.Mult,ast.UnaryOp,ast.USub,ast.Constant,ast.Name,ast.Load)) for n in ast.walk(etr))
E=eval(compile(etr,'<archive polynomial>','eval'),{'__builtins__':{}},e_names)
assert len(E)==414
rows=defaultdict(int)
for (i,j,l),a in E.items():
    for k in range(l+1):
        rows[14-i,j,k+8-i]+=a*comb(l,k)*2**(l-k)
rows={key:a for key,a in rows.items() if a}
assert min(k for i,j,k in rows)==0
def gcdmod(a,b,p):
    def trim(xs):
        while xs and not xs[-1]:xs.pop()
        return xs
    a=trim(a[:]);b=trim(b[:])
    while b:
        while a and len(a)>=len(b):
            offset=len(a)-len(b);f=a[-1]*pow(b[-1],-1,p)%p
            for j,g in enumerate(b):a[offset+j]=(a[offset+j]-f*g)%p
            trim(a)
        a,b=b,a
    return [u*pow(a[-1],-1,p)%p for u in a]
for p,Z in [(53,7),(317,117)]:
    R=[sum(a*pow(Z,i,p) for (i,b,k),a in rows.items() if b==j and k==0)%p for j in range(9)]
    assert R[7] and not R[8]
    G=gcdmod(R,[j*R[j]%p for j in range(1,9)],p)
    assert G==[-12%p,12,1]
    roots=[x for x in range(p) if (x*x+12*x-12)%p==0]
    assert not roots
    print('R(H=2)',p,R,'gcd',G,'no roots')
def vp(a,p):
    n=0
    assert a
    while a%p==0:a//=p;n+=1
    return n
def shrink(terms,p,weights,n):
    lowest=min(vp(a,p)+sum(x*y for x,y in zip(e,weights)) for e,a in terms)
    kept={}
    for e,a in terms:
        d=sum(x*y for x,y in zip(e,weights))-lowest
        b=(a*p**d if d>=0 else a//p**(-d))%p**n
        if d<0:assert a%p**(-d)==0
        if b:kept[e]=b
    return lowest,kept
def evalmod(terms,values,mod):
    return sum(a*prod(pow(r,i,mod) for r,i in zip(values,e)) for e,a in terms.items())%mod
from math import prod
u,eq1=shrink([((0,2*i,3*j),a) for i,j,a in U],2,[4,-1,-3],7)
e,eq2=shrink([((i,2*(j-1),3*l),j*a) for (i,j,l),a in E.items() if j],2,[4,-1,-3],7)
assert (u,e)==(-253,-14)
units=range(1,128,2)
pairs=[(k,h) for k,h in product(units,repeat=2) if not evalmod(eq1,[1,k,h],128)]
triples=[(c,k,h) for k,h in pairs for c in units if not evalmod(eq2,[c,k,h],128)]
assert (len(pairs),len(triples))==(64,256)
assert {(h%8,c*h**3%32) for c,k,h in triples}=={(1,3)}
print('dyadic 64,256; h0=1 mod8, c0*h0^3=3 mod32')
for h in range(0,243,27):
    def coeff(tr,mode):
        z={}
        for i,j,a in tr:
            r=i-1 if mode else 54-2*i
            assert j+r>=0
            if r<0:assert a%3**(-r)==0
            b=(a*3**r if r>=0 else a//3**(-r))*pow(h,j+r,243)%243
            z[i if mode else 2*i]= (z.get(i if mode else 2*i,0)+b)%243
        return z
    def evalone(terms,r):return sum(a*pow(r,i,243) for i,a in terms.items())%243
    mm,uu=coeff(M,True),coeff(U,False)
    B=[b for b in range(243) if not evalone(mm,b)]
    J=[j for j in range(1,243,3) if not evalone(uu,j)]
    assert B==[(187-5*h)%243] and J==[109]
    assert (-8*B[0]*J[0]*(h-2)-22+h)%243==0
print('triadic B,J,s congruences recomputed')
available={( (-2*h+3*h*h*t+(2-h**3)*t*t)%243,
                ((22-h**3)*((1-h*t)**3+2*t**3))%243)
                for h in range(0,243,3) for t in range(243)}
assert len(available)==1053
for x,z in {(x%9,z%27) for x,z in available}:
    ys={y%9 for y in range(27) if (x**3+y*y*z+z*z-2)%27==0}
    assert ys=={1,8}
x,y,z=-33880,1099,5661401
assert x**3+y*y*z+z*z==2 and (x%243,z%243) in available
assert sum(x%8==0 and x%3 in (0,2) for x in range(-33880,33881))==5647
print('1053 residues, y restrictions, endpoint and 5647 x checked')

def vt_hull(terms,p,m,dh=0,expected=None,stable_forms=False):
    weights={(i,j):vp(a,p)+m*j for i,j,a in terms}
    v=hull([(i,b,1) for (i,j),b in weights.items()])
    anchors=[]
    for i,b,_ in v:
        choices=[j for (u,j),bb in weights.items() if u==i and bb==b]
        assert len(choices)==1
        anchors.append((i,b-m*choices[0],choices[0]))
    if expected is not None: assert anchors==expected,(anchors,expected)
    result=[]
    for (i,b,j),(r,c,l) in zip(anchors,anchors[1:]):
        base=b+m*j
        order=Fraction(base-c-m*l,r-i)
        fac={}
        for u,s,a in terms:
            height=weights[u,s]
            gap=(r-i)*(height-base)+(u-i)*(base-c-m*l)
            speed=dh*((r-i)*(s-j)-(u-i)*(l-j))
            assert gap>=0 and speed>=0
            if not gap:
                if stable_forms:assert speed==0
                fac[u,s]=a//p**vp(a,p)%p
        result.append((order,fac))
    return result
mrows=[(i,3*j,a) for i,j,a in M]
urows=[(2*i,3*j,a) for i,j,a in U]
dyadic={
(0,2):[(0,10,3),(1,18,0),(4,24,3),(28,108,27)],
(1,2):[(0,29,54),(48,29,6),(54,38,0),(56,29,6)],
(0,-6):[(0,0,15),(8,24,39),(14,54,57),(19,73,66),(28,92,75)],
(1,-6):[(0,28,84),(16,20,84),(26,25,84),(36,24,78),(54,7,60),(56,0,57)]}
triadic={
(0,1):[(0,1,3),(1,0,0),(28,0,27)],
(1,1):[(0,0,54),(54,0,0),(56,2,6)],
(0,-2):[(0,1,15),(1,0,18),(10,0,45),(14,4,57),(19,0,66),(28,0,75)],
(1,-2):[(0,0,84),(18,0,84),(26,4,84),(36,0,78),(54,0,60),(56,2,57)]}
def residues(terms):
    return [(v,[(f,g) for f,g in product((1,-1), repeat=2) if not evalmod(initial,[f,g],3)]) for v,initial in terms]
for p,rays in [(2,dyadic),(3,triadic)]:
    for (ind,m),expected in rays.items():
        tests=vt_hull([mrows,urows][ind],p,m,1 if m>0 else -1,expected,p==3)
        if p==3: print('triadic ray',ind,m,residues(tests))
print('both dyadic and triadic half-axis supporting data verified')
for m in range(-5,2):
    vals=[[int(x) for x,_ in vt_hull(terms,2,m) if x.denominator==1] for terms in (mrows,urows)]
    print('dyadic isolated orders',m,vals)
for m in (-1,):
    vals=residues(vt_hull(urows,3,m))
    assert not any(roots for q,roots in vals if q.denominator==1)
    print('triadic isolated',m,vals)
for sign in (-1,1):
    moved=defaultdict(int)
    for i,j,a in U:
        for r in range(j+1):
            moved[2*i,r]+=a*comb(j,r)*sign**(j-r)*9**r
    tested=vt_hull([(i,j,a) for (i,j),a in moved.items() if a],3,0)
    for q,forms in tested:
        if q.denominator!=1:continue
        assert all(j==0 for i,j in forms)
        assert all(evalmod(forms,[w,1],3) for w in (-1,1))
    print('triadic unit disk',sign,[q for q,_ in tested])
for m,u,b in [(-2,5,-4),(-4,8,-7)]:
    sorted_weights=sorted((vp(a,3)+u*i+2*b*j+3*m*l,(i,j,l),a) for (i,j,l),a in E.items())
    assert sorted_weights[0][0]<sorted_weights[1][0] and sorted_weights[0][1:]==((8,6,6),2**22)
    print('triadic negative E',m,u,b,sorted_weights[0])
degs=defaultdict(dict)
for i,j,a in M:degs[i][j]=a
assert {j:a for j,a in degs[0].items()} == {j:a for j,a in enumerate(mul([0,-3],mul([-32,-40,1],[-32,-40,1]))) if a}
assert degs[28]=={j+9:a*2**92*13**3 for j,a in enumerate([comb(16,j)*(-2)**(16-j) for j in range(17)])}
r=polynomial([( (i-14)//3,0,a) for (i,j,a) in exp_at(M,2,28) if i in (14,17,20) and i+3*j==20])
assert [a*r[-1] for a in [-67108864,-147456,27]]==[27*a for a in r]
D=147456**2+4*27*67108864
assert isqrt(D//3)**2==D//3 and D%3==0
print('constant and leading M coefficients; same 1/3-edge residual, discriminant equals 3*%d^2'%isqrt(D//3))


# Runge: compare the infinity charts of the two birational parameter models.
def edge_residues(terms):
    from math import gcd

    coefficients={(i,j):a for i,j,a in terms}
    vertices=hull(terms)
    edge_forms={}
    for (i,j,_),(r,s,_) in zip(vertices,vertices[1:]):
        steps=gcd(r-i,j-s)
        numerator=(j-s)//steps
        denominator=(r-i)//steps
        residual=[coefficients.get((i+n*denominator,j-n*numerator),0)
                  for n in range(steps+1)]
        edge_forms[numerator,denominator]=[Fraction(a,residual[-1]) for a in residual]
    return edge_forms

m_infinity=edge_residues([(i,25-j,a) for i,j,a in M])
assert m_infinity[3,5]==[Fraction(81,524288),1]
assert m_infinity[1,3]==[Fraction(1,1151860736),Fraction(113408,1151860736),
                         Fraction(-154501120,1151860736),1]
assert all(m_infinity[1,3][-1] and
           (1151860736*z**3-154501120*z*z+113408*z+1)%3
           for z in range(3))
assert 1151860736==2**19*13**3
l_chart=[(i,5+i-j,a) for i,j,a in M]
l_forms=[([-3,32],1),([1,8],4),([1,24],4),([1,32],5)]
def product_powers(forms):
    result=[1]
    for coefficients,degree in forms:
        for _ in range(degree):
            result=mul(result,coefficients)
    return result

assert polynomial([(i,0,a) for i,j,a in l_chart if j==0])==product_powers(l_forms)
for center, slope, residual_constant in [
        (Fraction(3,32),(1,1),Fraction(3,128)),
        (Fraction(-1,8),(1,2),Fraction(-1,972)),
        (Fraction(-1,24),(1,2),Fraction(-1,6377292)),
        (Fraction(-1,32),(2,5),Fraction(-3125,43486543872))]:
    coefficients=defaultdict(Fraction)
    for i,j,a in l_chart:
        for k in range(i+1):
            coefficients[k,j]+=a*comb(i,k)*center**(i-k)
    shifted_l=[(i,j,a) for (i,j),a in coefficients.items() if a]
    expected=[residual_constant,0,1] if slope==(1,2) else [residual_constant,1]
    assert edge_residues(shifted_l)[slope]==expected
assert (972,6377292)==(3*18**2,3*1458**2)

u_infinity_terms=[(i,28-j,a) for i,j,a in U]
u_infinity=edge_residues(u_infinity_terms)
assert (0,1) in u_infinity
assert u_infinity[-2,5]==[162,1]
assert u_infinity[-2,3]==[131072,-2424832,-6016,1]
assert u_infinity[-1,1]==[Fraction(128,9),1]
w_forms=[([-2,1],4),([2,3],4),([-1,2],5)]
assert polynomial([(i,0,a) for i,j,a in u_infinity_terms if j==0])==[
       2**20*a for a in product_powers(w_forms)]
print('Runge infinity charts agree: residual norms for HC^3 and W^3/H^2:',
      -m_infinity[1,3][0],-u_infinity[-2,3][0])


