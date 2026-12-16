# X.17–18 · 实二次序的三阶类与极近因子

**新的坐标次序。** 仍设 $u=-z,\ v=z+y^2,\ uv=x^3-2,\ k=v-u$。注意这里研究的是由 $k$ 决定的二次序，与 X.2 由 $x$ 决定的二次序不同。假定 $x$ 是奇整数，所以 $u,v$ 为奇，$y=2q$ 为偶，$u+v$ 被四整除，故 $k=2l_0$ 且 $l_0$ 奇。令 $A=y^2/2=2q^2$。有
$$
 u=A-l_0,\quad v=A+l_0,\quad D=l_0^2-2=A^2-x^3 .
$$
$l_0=\pm1$ 时 $A^2+1=x^3$，只得 $A=0,x=1$。事实上高斯整数 $A\pm i$ 互素（公因子只能在 2 上，范数奇），唯一分解与单位均可开三次根给 $A+i=(a+bi)^3$。于是 $b(3a^2-b^2)=1$，只能 $a=0,b=-1$。余下 $|l_0|\ge3$。

## X.17 原始性与主类的精确参数

$D\ge7,\ D\equiv7\bmod8$，它严格夹在相邻平方之间。取实二次序 $\mathcal O=\mathbb Z[\sqrt D]$，不假定极大。令
$$
 \alpha=A+\sqrt D,\quad \beta=l+\sqrt D,\quad
 \varepsilon_l=(l^2-1)+l\sqrt D=\beta^2/2=l\beta-1,\quad l=\pm l_0 .
$$
两种符号的 $\varepsilon_l$ 互逆。$N\alpha=x^3,\ N\beta=2,\ N\varepsilon_l=1$。

**乘法与理想。** 若 $\gcd(x,y)=1$，则 $\gcd(x,2D)=1$。存在唯一可逆整理想 $I$ 满足 $I^3=(\alpha)$，且 $NI=|x|,\ I+\bar I=\mathcal O$。对 $p\mid x$ 在 $\mathcal O\otimes\mathbb Z_p$ 中 $D\equiv A^2\not\equiv0\bmod p$ 分裂，$\alpha-\bar\alpha=2\sqrt D$ 为单位。两分量的赋值是 $3v_p(x),0$，取三分之一即得 $I=(|x|,\alpha)$，别处无因子。局部化比较证明结论及唯一性。若 $I$ 非主，则在可逆理想类群中恰三阶。

$I$ 主当且仅当 $\alpha$ 在 $\mathcal O$ 内是单位乘一个立方。正向取生成元，反向由局部唯一性。后一性质本身迫使 $\gcd(x,y)=1$，因为若奇素数 $p\mid x,y$，模 $p$ 的序为 $\mathbb F_p[J]/(J^2)$，$\alpha$ 是非零幂零元 $J$，而一个立方乘单位不是单位就只能是零。

**基本单位。** 负范数单位不存在，因为 $a^2-Db^2=-1$ 模 4 不可能。令 $L=|l_0|$，基本正单位就是 $\varepsilon_L$。若 $1<a+b\sqrt D<\varepsilon_L$ 是单位，伴随为倒数，故 $a>0,\ 0<b<L$。于是
$$
 0<Lb-a=\frac{2b^2-1}{Lb+a}<1 ,
$$
末项因 $a>(L-1)b$ 且 $b\le L-1$。矛盾。一个正单位除以 $\varepsilon_L$ 的适当整数幂总可放入 $[1,\varepsilon_L)$。故模立方只余 $1,\varepsilon_{l_0},\varepsilon_{-l_0}$，负号吸收入立方。

$\alpha=(a+b\sqrt D)^3$ 时 $b(3a^2+Db^2)=1$，由 $D\ge7$ 排除。因而主类精确等价于存在一个选择 $l=\pm l_0$ 和整数 $a,b$，
$$
 \alpha=\varepsilon_l(a+b\sqrt D)^3 .
$$
模 2 时 $\varepsilon_l\equiv\alpha\equiv\sqrt D$ 是自逆单位，单位的立方等于自身。故 $a$ 奇，$b$ 偶。

**整数坐标。** 令 $w=a+lb$，则 $w$ 奇。写 $\gamma=w-b\bar\beta$，用 $\varepsilon_l\bar\beta=\beta,\ \varepsilon_l\bar\beta^2=2,\ \varepsilon_l\bar\beta^3=2\bar\beta$ 展开得
$$
 \varepsilon_l\gamma^3=(l w^3-3bw^2+2b^3)\beta-w^3+6wb^2-4lb^3 .
$$
故
$$
 2b^3-3bw^2+lw^3=1,\qquad A=l-w^3+6wb^2-4lb^3,\qquad x=w^2-2lbw+2b^2. \tag{18}
$$
消去 $l$，记 $J=2b^2-w^2$，则
$$
 l=\frac{1+3bw^2-2b^3}{w^3},\qquad x=\frac{J^2-2b}{w^2},\qquad
 2q^2 w^3=1+J^3-3bJ.                                           \tag{19}
$$
由 (18)，$(w,2b)=1,\ 3\nmid w$（否则 $2b^3\equiv1\bmod9$）。若 $|b/w|\le\sqrt2$，函数 $2t^3-3t$ 在该区间绝对值至多 $\sqrt2$，与 $|1/w^3-l|\ge2$ 冲突。故 $|b|\ge2,\ J>3b^2/2,\ 1+J^3-3bJ>0$，所以 $w>0$。

反过来，任取 $w>0$ 奇、$b$ 偶，使 (19) 第一式给奇整数 $|l|\ge3$，第三式有整数 $q$。从 (18) 得整数 $x$，既等于 (19) 第二式，又是 $N\gamma$。由直接展开得 $A+\sqrt D=\varepsilon_l\gamma^3$。于是取 $y=2q,\ z=l-A$ 或 $z=-l-A$ 都给原解，且 $x$ 奇、与 $y$ 互素。构造完全允许 $l$ 变化。是否存在无界的 $b,w$ 同时满足两个门槛仍未知。

## X.18 主类支撑的幂次节省和负底数的三阶条件

上述主类分支必有
$$
 x\ \ge\ 2 |b|^4/w^2>0,\qquad |l|\le 4|b/w|^3
   \le 4(x/2)^{3/4}w^{-3/2}.                                 \tag{20}
$$
第一式用 $J^2>9b^4/4,\ 2|b|\le b^4/4$，第二式用 $1+3|t|+2|t|^3\le4|t|^3$ 当 $|t|>\sqrt2$。特别地**每个负奇 $x$、$(x,y)=1$ 的整点都给出 $\mathbb Z[\sqrt{l_0^2-2}]$ 的非主三阶理想类**，与估计无关。正奇底数若 $|k|>8(x/2)^{3/4}$ 且互素也同样。没有要求理想类群秩或域判别式一致。

对 $N\ge2,\epsilon>0$，上述主类点在 $|x|\le N$ 的总数是
$$
 O_\epsilon(N^{3/10+\epsilon}).
$$
取 $W=N^{3/10}$。当 $w\le W$，(20) 给 $|b|\le (N/2)^{1/4}w^{1/2}$。由 (18)，$2b^3\equiv1\bmod w^2$。因 $(w,6)=1$，每素数的根至多三且均单，Hensel 和 CRT 得至多 $3^{\omega(w)}\ll_\epsilon w^\epsilon$ 个剩余类。求和
$$
 \ll_\epsilon \sum_{w\le W} w^\epsilon(1+N^{1/4}/w^{3/2})
 \ll_\epsilon W^{1+\epsilon}+N^{1/4}
$$
（可先缩小 $\epsilon$）。每对 $w,b$ 只给有界数目的整点。其余 $w>W$ 由 (20) 得 $|l|\ll N^{3/4}W^{-3/2}=N^{3/10}$。固定 $l$ 时 $2B^3-3BW^2+lW^3$ 是整二元三次型，判别式 $108(2-l^2)\ne0$。[Bennett 的二元三次型定理](https://personal.math.ubc.ca/~bennett/B-Cubic.pdf#page=1) 对至少两个不同复根的整三次型给出表示 1 的整数解至多十个，含可约情形。对 $l$ 求和即得。

这一估计只对主类分支。非主类、偶底数以及与 $y$ 不互素的奇底数仍可能承载无穷整点。特别不能从二次序有非平凡三扭反推出有一个满足指定迹与系数条件的生成元。
