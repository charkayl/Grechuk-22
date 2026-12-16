# Reuse arithmetic/Yun core from p7_degree5.py; enumerate p=5 exact degrees 6,7.
exec(open('p7_degree5.py',encoding='utf-8').read().split('# Targeted p=7')[0])
p=5
for d in (6,7):
 keep=[]; checked=0
 for cs in product(range(p),repeat=d):
  for lead in range(1,p):
   checked+=1; f=list(cs)+[lead]; c=powp(f,3,p);D=[0]*max(5,len(c))
   for i,x in enumerate(c):D[i]=(-4*x)%p
   D[4]=(D[4]+1)%p;D[0]=(D[0]+8)%p;tr(D)
   rr=r_odd(D,p)
   if rr<=2:keep.append((f,rr,len(D)-1))
 print(f'p=5 exact_degree={d} checked={checked} survivors={len(keep)}')
 for x in keep:print(x)
