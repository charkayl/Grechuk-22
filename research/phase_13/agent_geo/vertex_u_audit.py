import sys
sys.argv=['vertex_general.py','1']
src=open('../scripts/vertex_general.py',encoding='utf8').read().split('if True:')[0]
exec(src)
u=U//G
print('max wt',max(2*j+3*k for i,j,k in u.to_dict()))
print('odd A0 terms',[(i,j,k,int(v)) for (i,j,k),v in u.to_dict().items() if k==0 and v%2])
