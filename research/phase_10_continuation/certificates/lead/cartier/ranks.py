from cartier import *
import json
def rref(mat):
    rank=0;piv=[]
    for c in range(len(mat[0])):
        s=next((j for j in range(rank,len(mat)) if mat[j][c]),None)
        if s is None:continue
        mat[rank],mat[s]=mat[s],mat[rank]
        v=sc(mat[rank],I[mat[rank][c]])
        mat=[v if j==rank else [S[x][M[b[c]][y]] for x,y in zip(b,v)] for j,b in enumerate(mat)]
        rank+=1;piv.append(c)
    return rank,piv,mat
def odd(t):
    cols=[]
    for vec,top in [(sc(poly(t['X'],t['X']),6),4),(t['K'],6),([0]*4+sc(pot(t['Y'],3),11)+[0]*4,2)]:
        for k in range(1,2*top,2):
            cols.append([0]*k+vec+[0]*(2*top-k))
    mat=[[v[j] for v in cols] for j in range(1,24,2)]
    return mat
if __name__=='__main__':
    out=[]
    for line in open('f13_hits.jsonl'):
        t=json.loads(line);mat=odd(t)
        rank,piv,red=rref(mat[:])
        out.append(dict(point=t,mat=mat,rank=rank,reduced=red))
        print(t['Y'],rank)
    with open('ranks.json','x') as outp:json.dump(out,outp)
