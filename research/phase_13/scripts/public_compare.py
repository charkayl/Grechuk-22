"""Optional read-only cross-check of publicly available integer triples at a pinned commit."""
import csv,io,hashlib,urllib.request,json
from pathlib import Path
url="https://raw.githubusercontent.com/JAgbanwa/PolynomialDiophantineEquations/80d623d5a1ea1f41b66474e9aed54585d8cc09fa/diophantine_z2_y2z_x3_minus2_solution/integer_solutions_z2_y2z_x3_minus2/data/solutions_x_le_1e7.csv"
root=Path(__file__).resolve().parents[1]
r=urllib.request.urlopen(url,timeout=20).read()
assert hashlib.sha256(r).hexdigest()=='ff610f7ed3ec933915b556ef850ab6c2095e611fa70e76b79100891e56277db1'
triples=list(csv.reader(io.StringIO(r.decode('utf-8-sig'))))
assert triples[0]==['x','y','z']
other=set(tuple(map(int,row)) for row in triples[1:])
assert len(other)==len(triples)-1 and all(z*z+y*y*z+x**3==2 and y>=0 and abs(x)<=10**7 for x,y,z in other)
data=sorted((json.loads(p.read_text()) for p in (root/'blocks').glob('*.json')),key=lambda w:w['lo'])
here=set();ptr=-10**7
for row in data:
    a,b=row["lo"],row["hi"]
    if b<=-10**7 or a>10**7:continue
    assert max(a,-10**7)==ptr;ptr=b
    here.update((x,y,z) for x,y,u,v in row['hits'] if abs(x)<=10**7 for z in [-u,-v])
assert ptr>10**7
out=dict(source=url,sha256=hashlib.sha256(r).hexdigest(),public=len(other),local=len(here),
    only_public=sorted(other-here),only_local=sorted(here-other))
print(out)
assert json.loads(json.dumps(out))==json.loads((root/'checks/public_compare.json').read_bytes())
