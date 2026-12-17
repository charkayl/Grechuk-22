import ast
from collections import defaultdict
terms=ast.literal_eval([x for x in open('../checks/vertex_general.expected.txt',encoding='utf8') if x.startswith('factor 2 ')][0].split(' ',2)[2])
def val(n):return (abs(n)&-abs(n)).bit_length()-1
groups=defaultdict(list)
for j in range(1,41):
    for k in range(41):
        data=[(val(v)-i*j-2*t*k,i,t,v) for i,t,v in terms];m=min(x[0] for x in data)
        g=tuple((i,t) for a,i,t,v in data if a==m)
        if len(g)>1:groups[g].append((j,k))
for g,jks in groups.items():
    print(g,len(jks),jks[:15],jks[-3:])
