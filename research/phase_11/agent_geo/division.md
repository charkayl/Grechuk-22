# $J\mid X$ 排除、坏根下界和 $n=27$ 复审

独立复算 [X.130](../../phase_10_continuation/proofs/Double_Curves.md) 的一般微分式、[n27 草稿 §§1–5](../agent_lit/n27.md) 及其 $C=0$ 补证。局部代数使用特征零，计数保留 X.130 的外部前提。

## 排除 $J\mid X$

记 $\sigma=1,2$ 为端数，$\rho=1,0$ 对应 $\partial=d/dt,t\,d/dt$。置
$$
 D=8+cL^4=eJ^2-4X^3,\quad G=\partial L/J,\quad
 F=3L\partial X-4X\partial L,\quad U=X/J,\quad H=eF+48GU,\quad W=JH .
$$
原极阶记为 $n,m,w$，$m=4n/3$，$G,F$ 的每端极阶为 $g=n-w-\rho,\ f=2w-5n/3-\rho$。在 $U$ 正则处由 $D=J^2(e-4JU^3)$ 得
$$
 2cL^3G=e\,\partial J-6J(\partial J)U^3-6J^2U^2\partial U .
$$
模 J 有 $eF\equiv 3eL(\partial J)U\equiv6cL^4GU\equiv-48GU$，按 J 的全部重数成立。若 $J\mid X$，则 $J\mid H$。$GU$ 每端极阶为 $\eta=7n/3-2w-\rho$。因 $f,\eta<w$，这迫使 $H=0$。若 $w<n$，两个极阶差 $\eta-f=4(n-w)>0$，矛盾。

双端 $w=n$ 时 $G$ 为非零常数，$H=0$ 会先由 $eF=-48GU$ 迫使 $U$ 在非端点正则，即 $J\mid X$。$U$ 在两端均有 $n/3$ 阶极点，故有非端点的几何零点。设其阶为 $k\ge1$。

- $L,J$ 皆非零时，$F$ 阶为 $k-1$，而 $GU$ 阶为 $k$。
- $L=0$ 时 $eJ^2=8$，$\partial L=JG\ne0$，故 L 简单。首项比较给 $8(3k-4)=-48$，无正整 $k$。
- $J=0$ 时 $L\ne0$，上述微分式迫 $e\partial J=2cL^3G\ne0$，J 简单。于是 $X=JU$ 的首项微分多出 $k+1$，从 $eF/U$ 给 $-48G(k+1)=-48G$，矛盾。

因此 $H\ne0$ 无需特定 $e,c$。X.127 的首项也给独立核对：若 $w=n$ 且相消，首系数须有 $(J_w/L_n)^4=-24c/e^2$，右侧为 $-24$ 或 $96$，3 进阶为 1，在实二次端点系数域不可能。

## 坏根量化和 $1/15$ 分子下界

在 J 的任一几何根记 $j=\operatorname{ord}J,i=\operatorname{ord}X$，故 $j\le2i$ 且 L 为单位。写 $A=J/\gcd(J,X)$。好根 $i\ge j$ 时同余给 $\operatorname{ord}(AH)\ge j$ 及 $\operatorname{ord}W\ge2j$。坏根 $j>i$ 时记 $k=j-i\le i$，$d=\operatorname{ord}D\ge\min(2j,3i)$。则
$$
 \operatorname{ord}F=i-1,\quad
 \operatorname{ord}(GU)=d-1-2j+i,\quad
 \operatorname{ord}(AH)\ge j-1-\max(0,3k-j)\ge0.
$$
故 $\operatorname{ord}W\ge2j-k-1-\max(0,3k-j)\ge2j-3k$。首项可能相消不影响下界。

令 $a=\sum_{\rm 坏}k,\ B_*=\#\{\text{坏几何根}\},\ \Delta=\sum_{\rm 坏}(1+\max(0,3k-j))$。有 $\Delta\le a+B_*\le2a$。函数 $AH$ 非零、端点外无极点；可用 A 普通多项式且双端时常数项非零，故总极阶至多 $\sigma\eta+a$。J 根合计贡献至少 $\sigma w-\Delta$ 阶零点，因而
$$
 a+\Delta\ge \sigma(3w-7n/3+\rho),\qquad
 2a+B_*\ge \sigma(3w-7n/3+\rho),\qquad
 a\ge \sigma(w-7n/9+\rho/3).
$$
坏根处 $\operatorname{ord}F=i-1\ge k-1$ 且 $\operatorname{ord}G=d-1-j\ge k-1$，故 $a-B_*\le\sigma\min(f,g)$。结合上式，
$$
 B_*\ge \frac{\sigma}{3}\max(n-w+3\rho,\ 5w-13n/3+3\rho).
$$
X.127 的任一 J 闭根的剩余域包含 $L^4=-8/c$ 的四次 L 值（2 进阶分母为 4），故 $a,B_*,\Delta$ 皆为 4 的倍数。双端 $w=n$ 时 $G$ 恒定，$d=j+1$ 迫使简单好根或二重坏根 $(j,i)=(2,1)$。于是 $B_*=a\ge2\sigma n/9$。

对任一固定候选曲线，在归一化 $\mathbb P^1_{\mathbb Q}$ 上，$q=J/X$ 的零除子为有限坏根的长度 $a$，另在各端有 $m-w$ 阶零点。因此 $\deg q=a+\sigma(m-w)$，而 $\deg J=\sigma w,\ \deg X=\sigma m$。固定态射 $\mathbb P^1\to\mathbb P^1$ 的高度公式给
$$
 h(q)=\frac{a+\sigma(m-w)}{\sigma w}h(J)+O(1),\qquad
 h(X)=\frac{m}{w}h(J)+O(1).
$$
在整种子中 $J\ne0$，大 $h(J)$ 保证 $|X|>|J|$，于是
$$
 \log\frac{|J|}{\gcd(|J|,|X|)}
 =h(q)+h(J)-h(X)=\frac{a}{\sigma w}h(J)+O(1).
$$
小 $h(J)$ 和 $X=0$ 可并入常数，分子比值恒至少 1。由 $w\ge5n/6+\rho/2$ 和 $\rho\ge0$，得到 $a/(\sigma w)\ge1/15$ 及 $|J|/\gcd(|J|,|X|)\gg |J|^{1/15}$。有限曲线清单可对常数取最小值。此证明不依赖专门化 gcd 的逐素估计。

## $n=27$，$C\ne0$

所提供 n27 草稿 §§1–5 逐式通过。$n=27,w=24,\deg F=\deg G=2$；保留纵因子的类型因 $12\mid n$ 已排除。亏缺盘约化给 $9\mid N,\ W+b\ge N,\ 0\le f,b\le2$，因而 $N=9,18$。严格比较的三个极点预算正确，包括按 $1/3,2/3$ 加权的第一式。非零 $T_*$ 的次数比较给 $W\le7N/9+f$，严格亏缺使 $N=18$ 唯一边界点 $(f,b,W)=(2,2,16)$ 不成立；$N=9$ 仅剩 $f=2,b=0,W=9$，原短证的三整除法排除。

等范数时 $R=3^{-1/2}$、$j$ 为立方。稳定盘的外积对称函数论证适用，以 $N/\gcd(N,W)$ 判断奇半整数。$N=18$ 中需另算的 $W=21$ 由 $T_*\ne0$ 和 $M\ge12>8$ 排除；$N=9$ 只能进入两个共轭盘、$W=12,T_*=0$。$H,G_0$ 次数至多一而 $j/x$ 是有理函数立方，故 $j=d_0x$。

双盘的系数范数中，盘内普通导数的半径倍数和次数二多项式的半径平方须同时保留。外部 9 个 L 根中，距每个盘中心严格小于 D 的两组由共轭互换且互不交，从任一盘至少 5 个的缩放距离不小于 D，故 $O_*\ge D^5$。结合 $D_F,D_G\ge D$ 得 $\mu\ge pD^{1/3}>p$、$D_G>3D^2$，排除 $b=f=1$。剩余 $b=f=0$ 时，$x$ 在四个剩余点各三重，而 $C,A$ 在这些点均非零。以任一几何根为中心、缩到半径 $\sqrt\mu$ 后，三次项和一次项恰同为首阶，二次及高次项严格更小。剩余式 $a_3t^3+a_1t$ 可分，故每个余类中的三个根各简单。对 $J/\eta$ 可用 C 作归一化导数。只需由此得 J 简单，再由 $J\mid X^2$ 及两盘覆盖全 J 得 $J\mid X$，与一般代数式或草稿 §5 矛盾。

## $n=27$，$C=0$

此处 $p=1/3$。约化给 $N=9,\ W=24+f-b\ge22,\ 0\le f\le b\le2$，盘稳定。必须保留严格不等式 $R^2\tau<p\mu$ 和 $3^{-3/4}<R<3^{-1/2}$。

令 O、T 为选定盘外 L、J 根的缩放距离积，$D_F,D_G$ 为 F、G 全部根的缩放距离积；每个距离与 1 取最大。按首系数和盘内导数换元得
$$
 \mu=R^2 O^{5/3}D_F/T^2,\qquad D_G=p^{-2}\mu O/T.
$$
同时由 $\deg x=12$ 的单位首系数可知 $\mu\ge |12|=p$。为证明 $T\le O$，把外 J 根按另一 L 范数一盘分组。若某根阶为 j，则 $L-\lambda$ 在此处至少 $j+1$ 重，$\lambda$ 是该根的 L 值。L 和 $L-\lambda$ 在其盘中约化次数相同，故该盘 L 根的总重数至少 $j+1$。外 J 根总重数至多 2，于是对每个外盘都能用盘内 L 根总重数覆盖 J 根总重数；该外盘所有根到选定中心的距离恒定，一盘盘比较给 $T\le O$。因此 $D_G\ge p^{-1}>1$，矛盾于 $b=2$ 时两个 G 根全在所选盘内。

若 $b=1$，盘内唯一 G 根为 $\mathbb Q_3$ 点，可作平移中心。以 $3^{-t}$ 为半径，$\mu=3^{-v}$，由 $\deg\ell=9,\deg B=W+b=24+f,\deg A=27+f$ 得
$$
 9t\in\mathbb Z,\qquad (25+f)t-v\in\mathbb Z,\qquad (28+f)t-v\in\mathbb Z .
$$
$\deg A$ 用 $H=\ell A-xB$ 的高次项相消；导数归一化要计入换元后的额外半径。故 $3t$ 整。由盘稳定，外 J 首一积在 $\mathbb Q_3[t]$，所以 $v_3(R)\equiv Wt\pmod{\mathbb Z}$。$W=24$ 会迫 $v_3(R)$ 整，矛盾。$W=23$ 时 $f=0$，$1/2<v_3(R)<3/4$ 迫 $v_3(R)=2/3,\ t\equiv1/3\pmod{\mathbb Z}$，继而 $0<v\le1$ 给 $v=1/3$。$\deg j=23$ 非 3 的倍数，因此 $\tau=1$；算得 $R^2\tau=p\mu$，与所需严格不等式矛盾。

最后 $b=0$ 给 $f=0,W=24,T=1$。以任一盘内 L 或 J 根 $\alpha$ 为中心，其系数域 $\mathbb Q_3(\alpha)$ 的分歧指数记 e。上面两条关于导数首项的赋值约束相减得 $3et\in\mathbb Z$，因为未缩放 Taylor 系数的赋值在 $e^{-1}\mathbb Z$。盘稳定，可以按全部共轭轨道计数；轨道长度为相应分歧指数的倍数。用 L 的 9 根和 J 的 24 根总重数分别求和，得到 $27t,72t$ 整，故 $9t$ 整。最高项关系 $4X_m^3=-cL_n^4$（此处 $c=1$）给 $v_3(L_n)\in3\mathbb Z$。L 有 18 个外根，故 $\log_3 O=v_3(L_n)+27t>0$ 且为 3 的倍数。但 $\mu=R^2O^{5/3}D_F<1$、$D_F\ge1$、$v_3(R)<3/4$ 给 $\log_3 O<9/10$，矛盾。

所以 $n=27$ 完全排除。下一格 $n=30,\ w=28$ 给输出阶 104，$n\ge33$ 的粗下界已为 112。沿 X.130 的外部前提，双端仍只作对数贡献，四纤维倍点回整点对的条件计数界可以改为 $O(B^{1/104})$。这不保证 $n=30$ 的候选曲线存在。
