# R20｜四次式大平方素因子的阈值接口

**把 2026 年 9 月 24 日原稿中的一般四次式计数引理作为输入，可以严格证明所需幂次尾界。** 实际上对任意固定 $0<\alpha<1$，有某个 $\delta_\alpha>0$ 使
$$
 \#\{X<n\le2X:\ p>X^\alpha,\quad p^2\mid n^4+8
       \text{ 对某素数 }p\}\ll_\alpha X^{1-\delta_\alpha}.
$$
关键是论文已在 Proposition 12.2 和附录 A.1 将首个 quartic cell 向下扩到 $\alpha=1-10^{-6}$。虽然该命题写给 $T^4+1$，其证明所用一般算术及计数接口均适用于 $T^4+8$。本报告核验了替换接口与数值余量，不主张独立核证所调用的全文引理。 [OpenAI 原稿，Proposition 1.4、Proposition 12.2、Appendix A.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

## 1. 把临界带与两边分开

$p>X$ 直接用原稿 Proposition 1.4。只需新处理 $X^{1-10^{-6}}\le p\le X$。对这段按倍数 2 从下端作分段，最后一段截在 $X$，故每个区间的下端 $P=X^{\eta}$ 满足 $1-10^{-6}\le\eta\le1$。下节证明这些段有同一个幂次节省。选择每个输入的一个素因子即可进入 §§4–11 的 selected-point 计数。原稿用 $X<n\le2X$，与 Proposition 12.2 写的闭区间只差 $O(1)$。

一旦处理这个临界带，任何更低的固定指数都用初等计数。对 $\alpha<1-10^{-6}$，在 $X^\alpha<p<X^{1-10^{-6}}$ 内由 Hensel 得至多四个根余类模 $p^2$，因此
$$
 \sum_{X^\alpha<p<X^{1-10^{-6}}}4\bigl(X/p^2+1\bigr)
 \ll X^{1-\alpha}+X^{1-10^{-6}}.
$$
这里不需要素数分布。与其他段取最小节省即可。对 $\alpha\ge1-10^{-6}$，计数是已处理范围的子集。单独把 Proposition 1.4 的 $X$ 替换成 $X^{1-\eta}$ 会改变它所要求的输入区间。按固定模数把输入拆为进程只会使阈值下降固定倍数，模数随 $X$ 增长则没有固定多项式的常数保证。

## 2. 从 $T^4+1$ 迁移 Proposition 12.2 的检查

- **多项式条件。** $T^4+8$ 本原、首一、正首项。它在实数上无零点，因此如在 $\mathbb Q$ 上可约则由 Gauss 引理分成 $(T^2+aT+b)(T^2-aT+c)$ 的整系数首一因子。比较 $T$ 系数给 $a(c-b)=0$。若 $a=0$，则 $c=-b$ 与 $bc=8$ 矛盾。若 $b=c$，则 $b^2=8$，也不可。判别式为 $4^4\cdot8^3=2^{17}$，多项式的首项、判别式及 $[\mathcal O_K:\mathbb Z[\theta]]$ 所排除的素数只可能为 2。此时每个奇素数上的根自动单，模 $p^2$ 根数仍至多 4。Proposition 1.4 本身无需固定平方除子的局部条件。
- **Lemma 4.1，第 17 页。** $p>X$ 的算术使用是固定坏素数在阈值以下，以及 $p^k>X$ 令每根余类在长 $X$ 的输入段内至多有一值。临界带内素数趋于无穷，且 $p^2\ge X^{2-2\cdot10^{-6}}>X$，故两点均成立。固定好素数的秩一次素理想分解、固定类群代表与单位平衡只用 $P\le p\le2P$ 及 $|n-\theta_i|\asymp_f X$，仍给相同的 $a_i,b_i$ 上界及固定 $x$ 至多四个被选输入。无需使用 $T^4+1$ 的欧氏环特例。
- **Lemma 4.2 和 §§5–6，第 18–27 页。** 成对小盒使用平衡后的 $a_i,b_i$、$1/n=O(X^{-1})$ 与 $w<1$。行列式切割使用给定盒宽及 (10.4) 的严格余量。格基分组用的是辅助网格素数和权的上界，折叠后的常数由 fixed-$x$ 多重性控制。删除无限纤维的 Lemma 6.3 也是维数或次数界加此多重性。有界乘法常数只依赖固定多项式与格参数，可以在 $X\to\infty$ 前取定。
- **§§7–9 和 Theorem 3.1。** 四次曲面 Hilbert 阈值使用四个不同共轭根、嵌入矩阵和固定次数的次数/函数域条件。Proposition 8.1 所用 Galois 输入为不可约多项式的根传递性与迹配对，对 $T^4+8$ 适用。Proposition 8.2 的全局五次临界值例外集只依赖固定分裂域和四个不同根，仍为 $O_f(X^{1/5})$。Proposition 9.2 的曲线小计数使用整数坐标和固定输入/第一坐标块的多重性，其另一结论使用过滤权。适应性辅助素数是 Theorem 3.1 内部的参数，并无新的 $p>X$ 条件。临界带运行 §11.2 的数域路线，§11.1 直表面路线的常素数曲线不需要为此重证。
- **Proposition 12.2 的精确用途，第 46–47 页。** 本命题在原稿中已明确要求 $p^2>X$ 和固定坏素数排除，再重用前述一般引理。后续 §§12.2–12.4 的欧氏整环、负 Pell 方程及显式分解是另外的特例讨论，未用于该命题的临界带证明。 [原稿 PDF，第 46–47 页](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=46)

## 3. 严格的数值余量

沿用原稿附录 A.1，取 $\epsilon_0=10^{-6}$、上下权 $\eta_-=1-\epsilon_0,\eta_+=3001/3000$，以及 $b_-=2999/1500,b_+=2+2\epsilon_0$。设置 $t_*=1/2,\ w=24809/100000,\ \tau=1/50000$，得到
$$
 m=74427/100000,\quad u=76819/1200000,\quad
 v=313933/1000000,\quad v/u=1883598/384095\in[3/20,5].
$$
独立用有理数重算两条切割余量都严格正，$m<\min(\eta_-,b_-)$。在 $10^{-5}$ 网格上向上取整 (10.3) 的阈值根式，从维数四到一重得
$$
 (\bar\delta_4,\bar\delta_3,\bar\delta_2,\bar\delta_1)
 =(4729/100000,5097/100000,6899/100000,76819/1200000).
$$
位移后的主计数节省至少 $1941/100000$，无限纤维删除项节省 $15319/120000$。这两个分数分别是
$1-m-\sum_{h=1}^4\bar E_h-4\tau$ 和 $1-m-2u-2\tau$。
例如取 Theorem 3.1 的任意小代价为 $1/1000$，再用至多 $X^{1/1000}$ 吸收 $O(\log X)$ 个素数段，都还给临界带节省 $1/100$。全局五次值删除不必按段重复，且单独更小。结合 Proposition 1.4 的原节省 $\delta_+>0$，可以选任何正
$$
 \delta_\alpha\le\min(\delta_+,1/100,10^{-6},\alpha)
$$
作为整个尾部的节省。这里没有从 Proposition 1.4 的陈述中虚构有效的 $\delta_+$。 [原稿 PDF，附录 A.1，第 53 页](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf#page=53)

若实际需要对 $0<|n|\le H$ 且 $p>H^\alpha$ 的总尾界，对正输入作由 $H$ 向下的倍数 2 分段。每段自身尺度 $X\le H$，故 $p>H^\alpha$ 蕴含 $p>X^\alpha$。几何级数仍给 $O_\alpha(H^{1-\delta_\alpha})$。负输入用偶性，$n=0$ 单独处理。
