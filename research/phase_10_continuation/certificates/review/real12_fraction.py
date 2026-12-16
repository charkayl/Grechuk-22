import ast
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from pathlib import Path

def mul(a, b):
    c = [Q(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai*bj
    return c

def coeff(a, i):
    return a[i] if 0 <= i < len(a) else Q(0)

line = next(s for s in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
            if s.startswith("center "))
u = list(map(Q, ast.literal_eval(line[7:])))
assert len(u) == 23
x = [Q(0)] + u[:7] + [-Q(1)]
y = [Q(1)] + u[7:12]
K = [-Q(3)] + u[12:] + [-Q(2)]
x2, y2, K2 = mul(x, x), mul(y, y), mul(K, K)
x3, y3, y4 = mul(x2, x), mul(y2, y), mul(y2, y2)
f = [4*coeff(x3, i) - coeff(y4, i) + coeff(K2, i) - 8*(i == 0)
     for i in range(25)]
assert f[0] == f[24] == 0
rows = []
for i in range(1, 24):
    row = ([12*coeff(x2, i-j) for j in range(1, 8)]
           + [-4*coeff(y3, i-j) for j in range(1, 6)]
           + [2*coeff(K, i-j) for j in range(1, 12)])
    rows.append(row + [Q(i == j) for j in range(1, 24)] + [f[i]])
for k in range(23):
    pivot = next(j for j in range(k, 23) if rows[j][k])
    rows[k], rows[pivot] = rows[pivot], rows[k]
    rows[k] = [a / rows[k][k] for a in rows[k]]
    for j in range(23):
        if j != k and (v := rows[j][k]):
            rows[j] = [a-v*b for a, b in zip(rows[j], rows[k])]
inv = max(sum(map(abs, row[23:-1])) for row in rows)
eta = max(abs(row[-1]) for row in rows)
r = Q(1, 10**35)
L = 24*(sum(map(abs, x))+7*r)*49 + 12*(sum(map(abs, y))+5*r)**2*25 + 242
q = inv*L*r
assert inv <= 2622 and eta < Q(1, 10**45) and L <= 21106
assert q < 1 and eta + q*r < r and abs(y[-1])-r > Q(4, 5)
with localcontext() as ctx:
    ctx.prec = 18
    for label, value in [
        ("residual_inf", max(map(abs, f))), ("inverse_inf", inv),
        ("Newton_step_inf", eta), ("Jacobian_Lipschitz", L),
        ("contraction", q), ("self_map_bound", eta+q*r),
        ("y5_abs_lower", abs(y[-1])-r),
    ]:
        print(label, f"{Decimal(value.numerator)/Decimal(value.denominator):.12E}")
print("all exact inequalities passed")
