import ast
terms=ast.literal_eval([x for x in open('../checks/vertex_general.expected.txt',encoding='utf8') if x.startswith('factor 2 ')][0].split(' ',2)[2])
def val(n):return (abs(n)&-abs(n)).bit_length()-1
v=[(val(c)+24-i,i,t,c) for i,t,c in terms if (i,t)!=(36,36)]
print('min gap',min(v))
assert all(i<=36 and t<=36 for i,t,c in terms)
assert min(v)[0]>=1
