# 真实因子对中的有理平方斜率空区

## 1. 定理

设 $X\to\infty,\ 0\le\lambda\le 2/321$，允许 $\lambda$ 变化。令 $U=X^{1+\lambda}$，
$$
 \mathcal C=\{(n,u,v)\in\mathbb Z^3:X<n\le 2X,\ U<u\le 2U,\ uv=n^3+2\},\qquad s=v-u.
$$
**无条件结论。** 对充分大 X，任意 $P\in\mathcal C$，若有正整数 $c,d,\ d\le X^{1/100}$，使
$$
 \left|\frac{d^2u}{c^2}-n\right|\le X^{57/100},                        \tag{1}
$$
则
$$
                  \min_{y\in\mathbb Z}|s-y^2|>X^{1/10}.               \tag{2}
$$
阈值可统一于全部所列参数。特别是 $x=-n,z=u$ 的原方程整数点不会落在这些区域。去掉 (1) 后没有证明类似结论。该证明不依赖历史解析估计。

## 2. 两次有理间隙

反设 $s=y^2+j,\ |j|\le X^{1/10}$，取 $y\ge0$。定义
$$
 a=c/d,\quad C=a^4,\quad J=a^2j,\quad q=u/a^2=n+t,\quad
 t=\frac{d^2u-c^2n}{c^2}=\frac r{c^2},\quad k=\frac{2-t^3}{q}.
$$
此处 q 是正有理数。由 (1)，$a^2\asymp X^\lambda,\ C\ll X^{2\lambda},\ |J|\ll X^{1/10+\lambda}$。
有 $u\mid 2c^6-r^3$，因为 $r\equiv-c^2 n\bmod u$。该整数非零，否则有有理立方根 $\sqrt[3]2$。从而
$$
 c^4d^2 k=(2c^6-r^3)/u\in\mathbb Z\setminus\{0\},\qquad
 |t|\gg u^{1/3}/c^2\gg X^{1/3-2\lambda/3-.02}\gg X^{.309}.
 \tag{3}
$$
这里 $2c^6=o(u)$，即使 $c,d$ 不互素也成立。于是 $C,\sqrt{|J|}=o(|t|)$，且 $k=O(|t|^3/X)=o(t^2)$。

由于 $(n^3+2)/(n+t)=n^2-nt+t^2+k$，有
$$
 (ay)^2=n^2-nt+t^2+k-C(n+t)-J .
$$
记
$$
 h=2ay-2n+t+C,\qquad B=C-h,\qquad R=c^4d^8\ll X^{.12+2\lambda}.
$$
则 $c^2d^4 h\in\mathbb Z$。比较 $4(ay)^2$ 和 $(2n-t-C)^2$ 可得
$$
 h(2ay+2n-t-C)=3t^2-6Ct-C^2+4k-4J=(3+o(1))t^2 .
$$
因而 $0<h\ll t^2/X$，且 $h=o(|t|)$。这也给出第一条有效有理间隙 $h\ge 1/(c^2d^4)$。

把 $2ay=2n-t-B$ 代回，再将 $n=q-t$ 和 $qk=2-t^3$ 代入，得到
$$
 4qh=3t^2-6Bt-B^2-4J+4k,\qquad
 4k^2+(3t^2-6Bt-B^2-4J)k+4h(t^3-2)=0.                           \tag{4}
$$
设 $A=-4h/3,\ b=8h(h-9C)/27,\ k_*=At+b$。将 $k_*$ 代替 (4) 中第二式的 k，三次和二次项分别由 $3A+4h=0,\ 4A^2+3b-6BA=0$ 消去，余下 $Lt+M$，其中
$$
 \begin{aligned}
 L&=8Ab-6Bb-(B^2+4J)A
   =\frac{4h}{81}(-h^2+162hC+351C^2+108J),\\
 M&=4b^2-(B^2+4J)b-8h .
 \end{aligned}                                                     \tag{5}
$$
令 $D_0=1+h+C+\sqrt{|J|}=o(|t|)$。则 $|L|\ll hD_0^2,\ |M|\ll hD_0^3$，且 $k_*=o(t^2)$。将两次代入相减，差商 $4(k+k_*)+3t^2-6Bt-B^2-4J=(3+o(1))t^2$ 不为零，因此
$$
 |k-k_*|\ll hD_0^2/|t|\ll |t|^5/X^3 + |t|(1+C^2+|J|)/X.
$$
由 (3) 和各分母，$27R(k-k_*)\in\mathbb Z$。而
$$
 R|k-k_*|\ll X^{.12+2\lambda}\left(X^{-.15}
       + X^{-.43}(1+X^{4\lambda}+X^{.1+\lambda})\right)=o(1).
$$
第二条有理间隙迫使 $k=k_*$，于是 $Lt+M=0$。

## 3. 排除余下的退化关系

若 $L=0$，则 $108J=h^2-162hC-351C^2$。代入 (5) 得
$$
 M=h\left(\frac{32}{729}(h-9C)^3-8\right).
$$
因 $h>0$，$M=0$ 要求 $(h-9C)^3=729/4$。右侧的 2 进赋值为 $-2$，不是有理立方，矛盾。

若 $L\ne0$，设 $D_1=1+C+\sqrt{|J|}$。若 $h\ge1000D_1$，(5) 括号的绝对值至少 $h^2/2$，从而 $|t|=|M/L|\ll h$，与 $h=o(|t|)$ 矛盾。否则 $D_0\ll D_1$，且
$R(-h^2+162hC+351C^2+108J)$ 是非零整数。故
$$
 |t|\ll R D_1^3\ll X^{.12+2\lambda+3(.05+\lambda/2)}
                  \ll X^{.292}.
$$
这与 (3) 的 $.309$ 下界矛盾。至此证毕。数值比较采用 $2/321<.006231$。所有小量均有严格的统一幂余量。

## 4. 边界

(1) 允许分母随 X 增长，未固定某条代数曲线。取 $d=1$，则 $u$ 靠近 $c^2 n$ 时可用 $u\mid n^3+2$ 把两次展开余项变为精确关系。[同余伪样本](False_Tubes.md) 给出其中的显式非空性与规模。排除这些邻域不意味着覆盖了过渡区。有限程序只作检查。
