"""Lift test for symmetric Laurent maps after splitting their two poles over F_169."""
import json
from collections import Counter
from sextic_reductions import ROOT

P = 13
Q = 169
ADD = [[(a%P+b%P)%P + P*((a//P+b//P)%P) for b in range(Q)] for a in range(Q)]
MUL = [[((a%P)*(b%P)+2*(a//P)*(b//P))%P
        + P*(((a%P)*(b//P)+(a//P)*(b%P))%P) for b in range(Q)] for a in range(Q)]
NEG = [row.index(0) for row in ADD]
INV = [0] + [MUL[a].index(1) for a in range(1,Q)]


def fpow(a,n):
    if n < 0:
        return fpow(INV[a],-n)
    result = 1
    while n:
        if n % 2:
            result = MUL[result][a]
        n //= 2
        a = MUL[a][a]
    return result


def times(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            out[i+j] = ADD[out[i+j]][MUL[u][v]]
    return out


def rank(rows):
    a = [r[:] for r in rows]
    j0 = 0
    for col in range(len(a[0])):
        h = next((i for i in range(j0,len(a)) if a[i][col]),None)
        if h is None:
            continue
        a[j0],a[h] = a[h],a[j0]
        a[j0] = [MUL[INV[a[j0][col]]][x] for x in a[j0]]
        for i in range(j0+1,len(a)):
            v = NEG[a[i][col]]
            a[i] = [ADD[x][MUL[v][y]] for x,y in zip(a[i],a[j0])]
        j0 += 1
        if j0 == len(a):
            break
    return j0


def laurent(hit):
    h,x,y,z = [hit[t] for t in ('H','X','Y','Z')]
    assert h[2] == 1
    a,b = [t for t in range(Q) if ADD[h[0]][MUL[t][ADD[t][h[1]]]] == 0]
    denominator = fpow(ADD[b][NEG[a]],6)
    powers = []
    for i in range(7):
        row = [1]
        for _ in range(i):
            row = times(row,[NEG[a],b])
        for _ in range(6-i):
            row = times(row,[P-1,1])
        powers.append(row)
    coords = []
    for f in (x,y,z):
        data = [0]*7
        for u,line in zip(f,powers):
            data = [ADD[v][MUL[u][c]] for v,c in zip(data,line)]
        coords.append([MUL[INV[denominator]][u] for u in data])
    return coords


def transverse(hit):
    x,y,z = laurent(hit)
    if not all(c[0] and c[-1] for c in (x,y,z)):
        return None
    constants = [v for v in range(1,Q) if all(
        vals[3-i] == MUL[sgn][MUL[fpow(v,i)][vals[3+i]]]
        for vals,sgn in ((x,1),(y,P-1),(z,1)) for i in range(4))]
    assert len(constants) == 1
    v, = constants
    x2, yz, y2 = times(x,x),times(y,z),times(y,y)
    dz = y2[:]
    for i,w in enumerate(z):
        dz[i+3] = ADD[dz[i+3]][MUL[2][w]]
    derivs = [[MUL[3][w] for w in x2], [MUL[2][w] for w in yz], dz]
    cols = []
    for n,coef in enumerate(derivs):
        for i in range(0 if n == 1 else 1,4):
            vector = [0]*7
            vector[3+i] = 1
            if i:
                c = fpow(v,i)
                vector[3-i] = c if n == 1 else NEG[c]
            linear = times(coef,vector)
            assert linear[9] == 0 and all(
                linear[9-j] == NEG[MUL[fpow(v,j)][linear[9+j]]] for j in range(1,10))
            cols.append(linear[10:])
    rows = [list(line) for line in zip(*cols)]
    return rank(rows),v


if __name__ == "__main__":
    hits = json.loads((ROOT/'compute'/'PellRound3Hits.json').read_text())
    counts = Counter()
    for i,hit in enumerate(hits):
        result = transverse(hit)
        if result is not None:
            counts[hit['type'],result[0]] += 1
            print(i,hit['type'],*result)
    print("type, transverse rank:",sorted(counts.items()))
