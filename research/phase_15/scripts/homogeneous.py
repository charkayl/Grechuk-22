"""Exact low degree certificates by evaluation of the Sylvester determinant."""
if not __debug__: raise SystemExit("Enable Python assertions")
from itertools import permutations
assert __debug__
def cubic(w,x):
    R=w*w-1
    Z=4+3*R*x
    return Z*(4*w*w*(6+3*R*x*x)-Z*Z)-8*w**4*(4+R*x**3)
def ninth(w):
    return sum(v*w**i for i,v in enumerate((-1945,17523,-2628,-23076,6642,6858,-4212,972,351,27)))
def resultant(w):
    R=w*w-1
    A=[16+24*w**3-24*w*w,24*R,9*R*R-12*w*w*R]
    B=[12-4*w,9*R,0,-w*R]
    mat=[[0]*i+p+[0]*(5-i-len(p)) for p in [A,B] for i in range(6-len(p))]
    D=0
    for u in permutations(range(5)):
        term=(-1)**sum(u[i]>u[j] for i in range(5) for j in range(i+1,5))
        for i,j in enumerate(u):term*=mat[i][j]
        D+=term
    return D
# degrees of entries at most 4, so determinant has degree <=20
for w in range(-10,11):
    assert resultant(w)==8*w*w*(w*w-1)**2*ninth(w)
v=[cubic(2,x)%5 for x in range(5)]
u=[ninth(x)%11 for x in range(11)]
assert 0 not in v and 0 not in u
assert (3*(4-1)*(12*4*(4-1)-9*(4-1)**2)-8*2**4*(4-1))%5
assert 27%11
print('mod 5',v,'mod 11',u,'resultant verified by interpolation')
