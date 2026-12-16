"""Independent check of the IX.24 table, using only Python's standard library."""
import sys,json,math,itertools
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
if not __debug__:raise RuntimeError("run with assertions enabled")
folder=Path(sys.argv[1]);sys.path.insert(0,str(folder/'inherited'))
from predecessors import incoming
def load(p):return json.loads((folder/p).read_text('utf8'))
def cls(x,y,z):return x,abs(y),min(z,-z-y*y)
def canon(P):return cls(*map(F,P))
def primes_up_to(M):
 sieve=bytearray([1])*(M+1)
 for i in range(2,math.isqrt(M)+1):
  if sieve[i]:sieve[i*i::i]=bytes(1+(M-i*i)//i)
 return [i for i in range(2,M+1) if sieve[i]]
primes=primes_up_to(math.isqrt(5000**3+2))
@lru_cache(None)
def prime(p):
 if p<2:return False
 for q in primes:
  if q*q>p:break
  if p%q==0:return False
 return True
actual=Counter();count=0
with (folder/'compute/final/factor_matrix.jsonl').open(encoding='utf8') as f:
 for x in range(-5000,5001):
  r=json.loads(next(f));A=x**3-2
  assert (x,A)==(r['x'],r['A'])
  factors=r['factorization'];fd=dict(factors)
  assert len(fd)==len(factors)and math.prod(p**e for p,e in factors)==abs(A)
  assert all(p>=2 and e>0 and prime(p) for p,e in factors)
  ps=[p for p,e in factors if p>3 and e==1]
  assert ps==r['indexed_primes'] and r['d']==math.prod(ps)
  M=[[int(pow(A//p if p==q else q,(p-1)//2,p)==p-1)for q in ps] for p in ps]
  assert [''.join(map(str,row)) for row in M]==r['matrix_rows']
  ker=sum(all(sum(h*j for h,j in zip(v,row))%2==0 for row in M) for v in itertools.product((0,1),repeat=len(ps)))
  assert ker==2**r['nullity'] and len(ps)==r['rank']+r['nullity']
  tau=math.prod(e+1 for p,e in factors if p not in ps)
  assert r['bound']==4*tau*ker
  sol=[];total=0
  for vec in itertools.product(*[range(e+1)for p,e in factors]):
   u0=math.prod(p**k for p,k in zip(fd,vec))
   for u in (u0,-u0):
    v=A//u
    if u+v<0:continue
    y=math.isqrt(u+v)
    if y*y!=u+v:continue
    mask=sum(1<<i for i,p in enumerate(ps)if not u%p)
    sol.append([u,v,y,mask,u//math.gcd(abs(u),r['d'])])
    total+=1+bool(y);actual[cls(x,y,-u)]+=1+bool(y)
  assert sorted(sol)==sorted(r['legal_factor_pairs'])and total==r['R']<=r['bound']
  count+=total
 assert next(f,None) is None
assert count==158 and len(actual)==40
s=load('compute/primitive/results.json')['all_representatives']
tested={cls(p['x'],p['y_abs'],p['z']):p['all_four_success'] for p in s}
assert len(s)==len(tested)==40 and set(tested)==set(actual)
bfs=load('compute/final/bfs_audit.json')
extra=load('compute/closure/closure.json')
assert not extra['interrupted'] and not extra['nonintegral_predecessors']
saved={canon(q['canonical']):[] for q in bfs['visited_orbit_classes']}
for row in bfs['torsion_records_detail']:saved[canon(row['target'])].append(row['edge'])
assert sum(map(len,saved.values()))==bfs['raw_incoming_records']==16
for r in extra['visited_new_or_unverified_classes']:saved[canon(r['point'])]=r['incoming_edges']
assert set(saved)=={k for k in tested if not tested[k]}|{cls(301,330,-108649)}
generated={cls(-2,3,1),cls(1,0,1),cls(0,1,1)}
arcs=Counter()
for target in sorted(saved):
 t=tuple(map(int,target))
 edges=incoming(t)
 assert edges==saved[target] and bool(edges)==(target in generated)
 for kind,raw,shift,data in edges:
  assert canon(raw) in generated
  arcs[(int(canon(raw)[0]),t[0])]+=1
assert len([k for k in tested if tested[k]])==29
assert sum(v for k,v in actual.items()if tested[k])==116
assert sum(actual[k]for k in generated)==10
print(json.dumps(dict(ordered_points=count,orbits=len(actual),primitive=148,generated=10,
                      tested_incoming=len(saved),arcs=[[a,b,c]for (a,b),c in sorted(arcs.items())]),indent=2))
