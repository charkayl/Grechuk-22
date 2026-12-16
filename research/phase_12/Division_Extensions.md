# XII.6　任意次数的二倍曲线和按根基细分的点对计数

沿 [XI.5](../phase_11/proofs/Division.md) 记号，在一端或两端有理曲线上有
$$
 eJ^2=4X^3+8+cL^4,\quad J\mid X^2,\quad
 G=\partial L/J,\quad F=3L\partial X-4X\partial L .
$$
端数记 $\sigma$，单端 $\rho=1$，双端 $\rho=0$。L、X、J 每端极阶分别为 $n,4n/3,w$。局部几何只要求 [X.130](../phase_10_continuation/proofs/Double_Curves.md) 列出的曲线条件。对所有算术点使用固定有限条曲线归约时需整数 abc、四项 HA、Siegel 及原有归约，不能省略。

## 不预设次数的根约束

在 J 的内点零处记 $j=\operatorname{ord}J, i=\operatorname{ord}X$。由于 $j\le2i$、L 为单位，
$$
 \operatorname{ord}G\ge\min(j,3\lceil j/2\rceil-j)-1 .
$$
所以 G 为单位时只有 j=1 或 $(j,i)=(2,1)$。三重以上的根要实际消耗 G 的零点次数，总量不超过 $\sigma(n-w-\rho)$。X.130 的每个有理闭根都带四次 L 值，故当此总量小于 4 时，J 的所有根都是这两种。此说法按射影归一化上有理定义的根集合应用，双端的参数本身允许定义在分裂域。

定义缺陷 $A=J/\gcd(J,X)$，按端外零除子理解。则 $A^2\mid J,\ A\mid\partial J$。在三进亏缺盘的剩余类上记 x 和 j 的约化根重数为 i,k，C、$G_0$ 的约化阶为 d,g。这里小写字母改用约化记号。若 C 非零，该类 A 的实际总重数满足
$$
 \max(0,k-i)\le a_\beta\le\min(\lfloor k/2\rfloor,d).
$$
这是按盘归一化后用 Gauss 范数乘法和根数相加的结果。若 g=0 且 $k<2i$，则由 $x^2H/j=8G_0+\ell C$ 得 $d=0$，类中实际 J 根全部简单。若 $k=2i,g=0$，则全为二重坏根。严格导数比较下，分别由两种对数差的极点数得
$d\ge2k-i-2a_\beta,\ d\ge k+a_\beta-i$，因此第一种情形更有 $k\le i/2$。[完整局部稿](agent_review/Division_Extension.md) 另列 $C=0$ 的部分推进，后者未用作全局定理。

## 条件计数随根基门槛变化

固定保留 y 的正负二倍，$J=2z_{\rm in}+y^2$。令 $B$ 限制 $|x_{\rm out}|$。在任意**单端**无限贡献曲线上有
$$
 a=\deg A\ge4\left\lceil (w-7n/9+1/3)/4\right\rceil,\quad
 \operatorname{rad}|J|\ll |J|^{1-a/w},\quad
 d_{\rm out}=16n/3-2w .
$$
第一式合并 XI.5 与闭根次数为 4 的倍数。第二式由 XI.5 的精确高度比较
$\log(|J|/\gcd(|J|,|X|))=(a/w)\log|J|+O(1)$
及 $J\mid3X^2$ 得到。故对固定 $\theta$，若只计 $\operatorname{rad}|J|\ge|J|^\theta$，可舍去所有 $1-a_{\rm low}/w<\theta$ 的格，其中 $a_{\rm low}$ 是第一式右侧。等号不排除。每余格按 $B^{1/d_{\rm out}}$ 计，双端总计 $O(\log B)$。这是针对任意次数的一条筛选规则。

例如 $n=30,w=28$ 时 $a\in\{8,12\}$，G 一次，所有根限为简单或二重，故简单根至多 12 个。此格 $1-a/w\le5/7$。因此每个固定 $\theta>5/7$ 时，上述**受限点对**数
$$
 \ll_\theta B^{1/112}.
$$
因为更低格已由 XI.4–6 及历史输入排除，$n\ge33,\ w\le n-1$ 给 $d_{\rm out}\ge10n/3+2\ge112$。这里只在原条件归约所得固定有限条曲线上求和。亦可用 $\theta>3/4$ 排除 $n=33,w=32$（$a\ge8$），其余 $n=33$ 有 $w\le28$ 从而 $d_{\rm out}\ge120$，$n\ge36$ 有 $d_{\rm out}\ge122$。于是这一门槛下是 $O_\theta(B^{1/120})$。

在 $\theta=14/15$ 的端点，单端由于 $\rho=1$，有 $a/w>1/15$，所以仅余双端和有限例外，总量 $O(\log B)$。若 $\theta>14/15$，连双端也只能有有限多点对。

全体点对的条件指数仍为 [XI.6](../phase_11/proofs/Double_104.md) 的 $1/104$。此处的 112、120 只针对根基达到指定下限的保留 y 子集。没有排除 $n=30$，更没有由此排除原方程的大解。
