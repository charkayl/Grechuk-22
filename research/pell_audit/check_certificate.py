"""Read-only certificate check. Inputs: M-expanded.txt and irreducibility-certificate.json."""
from math import comb, gcd
from pathlib import Path
import json
import re
from irreducibility import add, mul, power

root=Path(__file__).resolve().parent
text=(root/"M-expanded.txt").read_text(encoding="ascii").splitlines()
assert text[0]=="M(C,H) =" and len(text)==386
coeff={}
for line in text[1:]:
    m=re.fullmatch(r"([+-]) ([1-9][0-9]*)(?:\*C(?:\^([1-9][0-9]*))?)?(?:\*H(?:\^([1-9][0-9]*))?)?",line)
    assert m
    sign,a,i,j=m.groups()
    ij=(int(i or ("*C" in line)),int(j or ("*H" in line)))
    assert ij not in coeff
    coeff[ij]=int(a)*(1 if sign=="+" else -1)
assert gcd(*coeff.values())==1 and max(i for i,j in coeff)==28 and max(j for i,j in coeff)==25
lc=coeff[28,25]
assert {j:a for (i,j),a in coeff.items() if i==28}=={9+j:lc*comb(16,j)*(-2)**(16-j) for j in range(17)}
assert {(i,a) for (i,j),a in coeff.items() if j==0}=={(1,262144)}
assert sum(a*2**j for (i,j),a in coeff.items() if i==0)==-69984
cert=json.loads((root/"irreducibility-certificate.json").read_text())
p,h=cert["prime"],cert["H"]
assert (p,h)==(17,13)
f=[sum(a*h**j for (i,j),a in coeff.items() if i==r)%p for r in range(29)]
assert f==cert["coefficients"] and f[-1]!=0
x=[0,1]
for k in (4,14,28):
    item=cert["checks"][str(k)]
    u=power(x,p**k,f,p)
    assert u==item["frobenius"]
    if k==28:
        assert u==x
    else:
        assert add(mul(item["A"],f,p),mul(item["B"],add(u,x,p,-1),p),p)==[1]
print("Read-only verification passed: printed 385 terms, primitive in C, degree 28 preserved,")
print("all three Frobenius residues and both supplied Bezout identities matched.")
