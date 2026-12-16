# 奇母底数的模 2 导数限制

沿用 [两步切线](DoubleTangent.md)。若 $a$ 为奇数，$U,V,f,h$ 都是 2 进单位。把第一步参数改成 $q=r/U$，即 $t=2q-h$。记 $H(q)=P(2q-h)$。这里必须对 **q 坐标** 的系数取 2 进 Gauss 赋值。

**结论。** 若给出无穷整点且 $v_2(H)\ge0$，则 $H$ 必是多项式且 $v_2(H)\ge1$。若还有 $a\equiv3\bmod4$，则 $U\equiv3\bmod4$。

## 1. 有限极点

写 $D=fq(h-q)-3a,\ b=a+D,\ D_*=fh^2-12a,\ G_*=8+hD_*$，则 $G_*$ 为 2 进单位，
$$
 R_0/U=q+2(2q-h)/G_*+D_*D/(G_* f),\quad
 S_0/V=h-q-2(2q-h)/G_*+D_*D/(G_* f).
$$
模 2 时置 $B=q^2+q,\ L=B+1$，有
$$
 b=B,\quad D=L,\quad u=(q+1)^3,\quad v=q^3,\quad
 R_0=(q+1)^2,\quad S_0=q^2.
$$
因 $u,v$ 首项为单位，$A=uvH$ 为 2 整多项式。如果在 $u=0$ 有可消的单极，[同余推导](DoubleTangent.md) 给出
$$
 T=vR_0+A,\qquad u\mid T,\quad b(T/u)\equiv v\bmod u.
$$
$T/u$ 的系数仍 2 整。模 2 取 $q=1$，最后同余变为 $0=1$。在 $v=0$ 的单极同理，取 $q=0$ 即矛盾。因此 $H$ 为多项式。

## 2. 特征 2 的导数

置 $M=B^2+B+1,\ J=B\bar H$。直接展开得
$$
 \bar W=L^2+MJ+J^2+LJ^3 .
$$
此式在 $q=0$ 取值为 1，故非零。由 $s(W)\le2$，可把 $W=Y^2Q$ 写成 2 整且 $\deg Q\le2$。以下都在 $\mathbb F_2[q]$ 中计算，并把 $\bar Q$ 简记为 $Q\ne0$。由于 $Q\bar W$ 是平方，
$$
 0=(Q\bar W)'=J^2\big((QLJ)'+Q'\big)+(QMJ)'+Q'L^2.
$$
当 $\deg J>5$ 时，后两项次数小于 $2\deg J$，故 $(QLJ)'+Q'=0$，$(QMJ)'+Q'L^2=0$。前式乘 $M$，后式乘 $L$ 再相加，利用 $M'=L'=1$ 得
$$
 QB^2J+Q'B^3=0,
$$
与 $\deg J>5$ 矛盾。因此 $\deg\bar H\le3$。对 16 个 $\bar H$ 及 7 个非零 $Q$ 直接检验，仅 $\bar H=0$ 可能。可用以下独立穷举复核，多项式低次系数对应整数的低位。

```python
def mul(a,b):
    v=0
    while b:
        if b&1:
            v ^= a
        a <<= 1
        b >>= 1
    return v
B,L,M=6,7,19
assert M == (mul(B,B)^B^1)
hits=set()
for H in range(16):
    J=mul(B,H)
    W=mul(L,L)^mul(M,J)^mul(J,J)^mul(L,mul(J,mul(J,J)))
    for Q in range(1,8):
        if not mul(Q,W)&0xAAAAAAAA:
            hits.add(H)
assert hits == {0}
```

## 3. 代回整点的附加条件

若 $q$ 的 2 进赋值为 $-e<0$，则 $b,u,v$ 极阶为 $2e,3e,3e$。切平面 $v u_2+u v_2=3b^2 B_2-b^3-4$ 的右边极阶为 $6e$，左边至多 $3e$，其中 $B_2$ 指第二步输出底数。故命中整点时 $q$ 为 2 整。由 $\bar H=0$ 及 $W_H\equiv BM=0\bmod2$ 在 $H=0$、整数剩余类 $q$ 处成立，得到 $W(H)\equiv W(0)\bmod4$，此处 $W(0)$ 指偏移取零，第一步参数 q 保持不变。

当 $a\equiv3\bmod4$，有 $f\equiv1,\ h\equiv3,\ D_*\equiv1,\ G_*\equiv3,\ V\equiv U\bmod4$。将 $q\equiv0,1,2,3\bmod4$ 依次代入第 1 节公式，均得 $W(0)\equiv-U\bmod4$。因此 $U\equiv3\bmod4$。

## 4. 负赋值时分子约化的限制

设 $v_2(H)=-k<0$，令 $H_*=2^kH$，$H_0=\overline{H_*}$。则 $H_0$ 是非零多项式且
$$
 B\mid H_0,\qquad
 L\nmid H_0\ \Longrightarrow\ H_0=B\,J_0^2\ \text{且}\ 2\mid k,
 \qquad J_0\in\mathbb F_2[q].
$$
这里仍以 $B=q^2+q,\ L=B+1$ 记。

先据极点同余，写 $H=J-iR_0/u+jS_0/v$，其中 $J\in\mathbb Q[q]$，$i,j\in\{0,1\}$。两个有理极部的 2 进 Gauss 赋值都非负，故 $2^kJ$ 是 2 整多项式且约化为 $H_0$。在 $q=0,1$ 这两个具体整数处，$b$ 偶而 $uv=b^3-2$ 的赋值恰为 1。偶因子 $u$ 或 $v$ 所对应的 $R_0$ 或 $S_0$ 也为偶，故两个极部在这两点取值同样 2 整。特别地，代入这两个值后 $H_*$ 的剩余类仍是 $H_0$ 在相应点的值。

令 $W(Z)=\sum_{i=0}^3w_i Z^i$ 表示偏移变为独立参数的式子，令 $F=2^{3k}W(H)$。它是 2 整多项式，且
$$
 \bar F=L B^3 H_0^3,\qquad
 F=w_3H_*^3+2^k w_2H_*^2+2^{2k}w_1H_*+2^{3k}w_0.
$$
在 $q=0,1$ 两处有 $v_2(w_3)=1$，且 $\bar w_2=B^2$ 为零。因此若 $H_0$ 在其中一点不消失，则 $F$ 在那里为 $2\bmod4$。另一方面，写 $F=Y^2Q$，$Y,Q$ 都是 2 整本原多项式且 $\deg Q\le2$。由于 $\bar F$ 在该点有至少三重零点，必有 $\bar Y=0$ 在该点成立，这使 $F$ 取值被 4 整除，矛盾。故 $B\mid H_0$。

若 $L\nmid H_0$，不可约二次式 $L$ 在 $\bar F$ 中恰出现一次，故 $\bar Q=L$。于是 $BH_0$ 为平方，结合 $B$ 无重根即得 $H_0=BJ_0^2$。最后在任一 $W(H)\ne0$ 的整点命中处，参数 $q$ 为 2 整且 $L$ 在 $\mathbb F_2$ 无根，故 $Q(q)$ 是 2 进单位。于是
$$
 3k+v_2\big(W(H)(q)\big)=v_2(F(q))=2v_2(Y(q)).
$$
中间的平方命中使 $v_2(W(H)(q))$ 为偶，故 $k$ 为偶。无穷命中时必有非零平方命中，因 $W(H)$ 非零多项式只有有限个零点。
