"""Exact simultaneous periodic-state sieve in the quotient S/(y -> -y)."""
import json,itertools,sys
from collections import Counter
def single(p,K):
 sq={x*x%p for x in range(p)}
 states={(x,t,b)for x in range(p) for t in range(p)for b in range(p)if (t*b+2-x**3)%p==0 and (-t-b)%p in sq}
 m={}
 for (x,t,b) in sorted(states):
  nxt={}
  for k in K:
   u=(x-k*t)%p
   w=(b-k*(u*u+x*u+x*x))%p
   assert ((u+k*t)%p,(w+k*(x*x+x*u+u*u))%p,t)==(x,b,t)
   if (u,w,t) in states:nxt[k]=(u,w,t)
  m[(x,t,b)]=nxt
 return m
def core(m):
 # two-sided trimming, every cycle survives each round
 layers=[]
 while m:
  sources={w for links in m.values()for w in links.values()}
  keep={v for v,links in m.items() if v in sources and links}
  if len(keep)==len(m):break
  layers.append(len(m)-len(keep))
  m={v:{k:w for k,w in m[v].items()if w in keep}for v in sorted(keep)}
 return m,layers
def product(g,h):
 return {(v,u):{k:(a[k],b[k])for k in a if k in b}for v,a in g.items()for u,b in h.items()}
def run(K,primes,limit=300000):
 d={'K':K,'factors':[],'joint':[]}
 c=[]
 for p in primes:
  f=single(p,K);g,layers=core(f)
  c.append((len(g),p,g));d['factors'].append([p,len(f),len(g),layers])
 acc={0:{k:0 for k in K}}
 for size,p,g in sorted(c):
  if len(acc)*size>limit:break
  h=product(acc,g);acc,layers=core(h)
  d['joint'].append([p,len(h),len(acc),layers])
  if not acc:break
 d['acyclic']=not acc
 return d
if __name__=='__main__':
 out=[run(list(k),[3,5,7,11,13,17,19,23,29,31,37,41,43,47])for k in ((2,3),(2,3,5),(2,3,5,6))]
 print(json.dumps(out,indent=2))
