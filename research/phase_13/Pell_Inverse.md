# 比例接触模型的反向 Pell 判定

**定理。** 给定 [XIII.52](Proportional_Contact.md) (1) 中光滑的 Q，要求 $H=RS$ 在 6 处纤维为 $3+1$，在 $-3/4$ 有分歧点，无穷两点为实二次共轭。可以有限判定双盖正规化上是否有映为整数坐标的有理种子。一个这样的种子就足以产生无穷多个不同整数点。尚未找到符合要求的模型。

## 1. 输入与坐标

令 $G=(x^3-2)/(x-1)^2,\ u=(x-1)R,\ v=(x-1)S,\ y^2=u+v$。在 $G=H$ 上有 $uv=x^3-2$，原方程中 $z=-u$。用 [剩余参数](Residual_Parameter_Check.md) 检验候选时，取 XIII.52 §3 的 $a,t,q$ 与 $R_0^2=6a,\ S_0=6/R_0$ 反代
$$
 c=t a^2,\quad A=qa,\quad b=-R_0(3+t),\quad d=-R_0a(1+3t),\quad e=R_0^2(3+3t-q).
$$
逐项检查定理的假设。以下重新使用 q 表示纤维积上的函数。

6 上的三重点与单点由唯一性各自有理。选 Q 的有理参数 $\eta$ 使这两点依次为零和无穷。令
$$
 R=\frac{L_R(1,\eta)}{J(1,\eta)},\quad S=\frac{L_S(1,\eta)}{J(1,\eta)},\qquad
 J(a,b)=J_0 a^2+J_1ab+J_2 b^2,\quad \Delta=J_1^2-4J_0J_2.
$$
三二次型是 Q 的射影坐标。$J_0J_2\ne0,\ \Delta>0$ 且非平方。以 J 简记 $J(1,\eta)$。由 6 的纤维和直线 $R+S=0$ 的接触，
$$
 H-6=k\eta^3/J^2,\qquad L_R+L_S=hL^2,\qquad k,h\in\mathbb Q^\times.
$$
L 为有理一次齐次式。后一式来自将 $S=-R$ 代入 Q 后二次式判别式为零，首项 $-\lambda\ne0$，故二重交点不在无穷。两端 $L_R,L_S,L$ 都不为零。

## 2. 消去两处共同分歧

$G-6=(x-2)^3/(x-1)^2$。置 $q=(x-1)\eta/((x-2)J),\ V=\eta q$。直接得到
$$
 x-2=kqV,\quad x-1=kqJ(q,V),\quad
 1=kq\{J_0q^2+J_1qV+J_2V^2-V\}.                                      \tag{1}
$$
反解 $\eta=V/q,\ x=2+kqV$。在 $x\ne1,2$ 且 $\eta\ne0,\infty,\ J\ne0$ 的开集，两组公式都正则且互逆。泛纤维积几何整，因为底域扩张次数 3 与 4 互素，合成域次数必须为 12。

记 $B=2J_2V+J_1q-1$，则
$$
 q B^2=D(q)=\Delta q^3-2J_1 q^2+q+4J_2/k.
$$
在 $x=-1$ 与 H 在 $-3/4$ 的分歧点配对时，两侧导数均为零，给出开集内奇点。因 $q\ne0$，必有 $B=0,\ D=D'=0$。故写成
$$
 D=\Delta(q-\rho)^2(q-\sigma),\qquad \rho,\sigma\in\mathbb Q^\times.
$$
三次式有唯一几何重根，故这里不需要 H 的分歧点预先有理。允许 $\rho=\sigma$。于是
$$
 t=\frac B{q-\rho},\qquad q=\frac{\Delta\sigma}{\Delta-t^2},\qquad
 V=\frac{1-J_1q+(q-\rho)t}{2J_2}.                                    \tag{2}
$$
这给出商曲线的有理函数域。

## 3. 双盖上的多项式

有 $u=kq L_R(q,V),\ v=kq L_S(q,V)$。设 $Y=y/L(q,V),\ Z=tY$。因 $Y^2=khq$ 在 $t=\pm\sqrt\Delta$ 有简单极，双盖几何整。其函数域即光滑二次曲线
$$
                  Z^2-\Delta Y^2=-kh\Delta\sigma .                       \tag{3}
$$
反过来对 (3) 任一仿射点令
$$
 q=Y^2/(kh),\qquad W=\frac{Y-J_1qY+(q-\rho)Z}{2J_2},\qquad
 x=2+YW/h,\qquad y=L(Yq,W),
$$
$$
               u=L_R(Yq,W)/h,\qquad v=L_S(Yq,W)/h.                     \tag{4}
$$
在开集内 $W=YV$，以上式子都是多项式，故 $uv=x^3-2,\ u+v=y^2$ 延拓到整个仿射二次曲线，包含 $Y=0$、$L=0$ 和 $q=\rho$ 上的点。无须在特殊点对斜率作除法。无穷两点上 $Z/Y=\pm\sqrt\Delta$，$W/(Yq)$ 极限为 $(-J_1\pm\sqrt\Delta)/(2J_2)$，均非零，是 J 的根。因此 x 在两端极阶四，u、v 六，y 三。正规化上恰好只有这两点在仿射部分以外，且 x 非常数。

## 4. 分母与有限算法

若正规化上一个有理点给出整数 x，从 (1) 消去 V 得恒等式
$$
 k^2J_0 q^4+kJ_1(x-2)q^2-k(x-1)q+J_2(x-2)^2=0.                          \tag{5}
$$
一次清分母，首项即固定非零整数 A。故 $Aq\in\mathbb Z$，包括 $q=0$。写 $\Delta=d w^2$，其中 d 为正无平方因子整数，$d>1,\ w\in\mathbb Q^\times$。取正整数 M 同时清除
$$
                  w^2kh/A,\quad \Delta kh/A,\quad kh\Delta\sigma
$$
的分母。于是 $M(wY)^2,M Z^2$ 为整数，由有理数的平方可得 $I=M Z,\ K=MwY$ 都为整数。得到
$$
           I^2-dK^2=N,\qquad N=-M^2kh\Delta\sigma\in\mathbb Z\setminus\{0\}.
$$
将 (4) 代入 $Z=I/M,\ Y=K/(Mw)$，取 x、y、u、v 四个有理系数多项式的公共正分母 E。要求乘 E 后四个多项式同时为零模 E，恰好等价于全部坐标为整数。

由 Pell 定理找任一整数系数正单位 $\epsilon=a+b\sqrt d>1$ 且范数一。取正幂 $\epsilon^j\equiv1\bmod E\mathbb Z[\sqrt d]$，其存在性由有限单位群保证。乘以这一次幂的任意整数次方均保持范数与同余条件。每个可行解均能移到
$$
               1\le |I+K\sqrt d|<\epsilon^j .
$$
共轭绝对值不超过 $|N|$，故只需检查 $|I|,|K|\le a_j+d|b_j|+|N|$，其中 $\epsilon^j=a_j+b_j\sqrt d$。也可先用 $\epsilon$ 缩小基本区间，再对每个代表检查模 E 的有限轨道。计算规模可能很大，但必终止。

若有一个种子，该单位幂给出无限不同的有理参数点。由 x 非常数，其纤维有限，故得到无穷不同的 x，进而 $N(T)$ 无界。若无种子，仅排除这一输入的正规化有理整种子。奇异像点可能无有理提升，只有有限多个。XIII.52 的有限性没有给出输入清单，因此这里没有完成整个比例情形的判定。
