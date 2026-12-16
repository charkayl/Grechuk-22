exec(open('compute.py',encoding='utf-8-sig').read().split("print('P0'")[0])
coords=[s.cancel(x+(-B/A-a)*y) for x,y in zip(P0,R)]
print('b=a²',*[s.factor(f.subs(b,a*a)) for f in coords],sep='\n')
