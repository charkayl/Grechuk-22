import ast
line=[x for x in open('../checks/vertex_general.expected.txt',encoding='utf-8') if x.startswith('factor 1 ')][0]
terms=ast.literal_eval(line.split(' ',2)[2])
def val(n):return (abs(n)&-abs(n)).bit_length()-1
for i,t,v in terms:
    c=val(v)
    if i+2*t>20: print('bad weight',i,t,v)
    if (i,t)!=(12,4) and min(c+12-i, c+20-i-2*t)<=0: print('bad first',i,t,v)
    if (i,t)!=(8,6) and c-4+20-i-2*t+2*(12-2*t)<=0: print('bad second',i,t,v)
    b=c+20-i-2*t+8-2*t
    if b<=1: print('tie low',i,t,v,b)
