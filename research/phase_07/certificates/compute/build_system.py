"""Construct the exact (5,6,3) Laurent equations and divided differences."""
import json, platform, sys
import sympy as s

T,S=s.symbols('T S')
coefs={}
for name,e in [('X',5),('Y',6),('Z',3)]:
    coefs[name]={i:s.symbols(f'{name}_{i}') for i in range(-e,e+1)}
coefs['Y'][6]=s.Integer(1)  # scale normalization
def L(name,var):
    return sum(a*var**i for i,a in coefs[name].items())
X,Y,Z=(L(n,T) for n in ('X','Y','Z'))
F=s.expand(X**3+Y**2*Z+Z**2-2)
eqs={j:s.expand(F).coeff(T,j) for j in range(-15,16)}
ends={"saturated_nonzero":["X_-5","X_5","Y_-6","Y_6=1","Z_-3","Z_3"],
      "after_normalization_nonzero":["X_-5","X_5","Y_-6","Z_-3","Z_3"]}
Ds={}
for name,e in [('X',5),('Y',6),('Z',3)]:
    P=L(name,T); Q=L(name,S)
    D=s.cancel(T**e*S**e*(P-Q)/(T-S))
    assert not D.has(T**-1,S**-1)
    Ds[name]=s.expand(D)

# Endpoint equations: leading and next-to-leading coefficients at both ends.
endpoint={j:str(eqs[j]) for j in (15,14,-15,-14)}
manifest={
 "python":sys.version,"platform":platform.platform(),"sympy":s.__version__,
 "normalization":"Y_6=1",
 "equation_count":len(eqs),"equation_exponents":[-15,15],
 "equations":{"T^%d"%j:str(poly) for j,poly in eqs.items()},
 "saturation":ends,
 "endpoint_equations":endpoint,
 "divided_difference_definition":"D_P=T^e*S^e*(P(T)-P(S))/(T-S)",
 "divided_difference_T_degrees":{"X":s.Poly(Ds['X'],T).degree(),"Y":s.Poly(Ds['Y'],T).degree(),"Z":s.Poly(Ds['Z'],T).degree()},
 "divided_differences":{"X":str(Ds['X']),"Y":str(Ds['Y']),"Z":str(Ds['Z'])},
 "birational_open_condition":"gcd(D_X,D_Y,D_Z)=1 in algebraic closure of Q(parameters,S)[T]; equivalently a full-row-rank coefficient/Macaulay matrix, witnessed by at least one nonzero maximal minor coefficient in S; localize on each such nonzero coefficient."
}
print(json.dumps(manifest,indent=2))
