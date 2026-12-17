# 固定右端的最短变量完全和与整段主弧

记 $F=x^3+z^2+y^2z$。全篇固定 $F=2$，等价于 $w^2+4x^3-y^4=8,\ w=2z+y^2$。用原整格的记号
$$
 G(q,h)=q^{-2}\sum_{a\bmod q}^{*}\sum_{x,y,z\bmod q}
 e\!\left(\frac{a(F-2)+hy}{q}\right),\qquad e(t)=\exp(2\pi it).
$$
本稿只沿用 [X.67](../../phase_10_continuation/proofs/First_Harmonic.md) 的素幂估计与分母拆分、[X.68](../../phase_10_continuation/proofs/Extended_Arcs.md) 的 Poisson 化简。新输入是分裂素数上的高阶矩和绝对一阶矩严格上界。

**结论。** 置
$$
 \kappa_* =1-\frac{32039}{56250}
          =\frac{24211}{56250}=0.43041777\ldots .
$$
对固定 $C_0>0,\ \epsilon>0$ 及 $1\le |h|\le X^{C_0}$，有
$$
 \sum_{q\le X}|G(q,h)|
 \ll_{\epsilon,C_0} X(\log X)^{-\kappa_*+\epsilon}.                   \tag{1}
$$
用 [X.66](../../phase_10_continuation/proofs/Major_Arcs.md) 的固定实光滑权 $W$，令
$$
 S_T(\alpha)=\sum_{\mathbb Z^3}W(x/T^4,y/T^3,z/T^6)e(\alpha(F-2)).
$$
$W$ 紧支于 $X<0,Y>0,Z>0$，非负且在 $(-1,1,(\sqrt5-1)/2)$ 附近为正。取 $Q=T^3(\log T)^\tau$，以全部 $q\le Q$ 的既约分数为中心，半宽 $Q/(qT^{12})$ 的无交弧并记为 $\mathfrak M(Q)$。则
$$
 \int_{\mathfrak M(Q)}S_T(\alpha)d\alpha
 =T\,\mathfrak S\,\mathfrak J(W)
  +O_{W,\tau,\epsilon}\!\left(T(\log T)^{-\kappa_*+\tau+\epsilon}\right),
 \qquad 0\le\tau<\kappa_* .                                           \tag{2}
$$
例如 $\tau=43/100$ 时误差可写成 $O_W(T(\log T)^{-1/2500})$。这里 $\mathfrak S>0$ 取原三元格素数递增乘积，$\mathfrak J(W)=\int_{F=0}W\,dS/|\nabla F|>0$。原 X.68 的上限为 $1-1/\sqrt2$。式 (2) 控制了全部这些分母，仍未控制余弧有符号总和，不能由此声称整点无穷。

## 1. 素数层与归一化 Fourier 变换

若 $p>3,\ p\equiv2\bmod3$，由立方置换有 $G(p,h)=0$。其余取 $p\equiv1\bmod3$。选非平凡三次特征 $\chi$，二次特征 $\phi$，令 $\eta=\phi\chi$ 为六次特征，零处均延为 0。置
$$
 g(y)=y^4+8,\quad
 K_p(h)=-\frac1{\sqrt p}\sum_{y\bmod p}\eta(g(y))e(hy/p).
$$
固定 $y$，在 $w^2+4x^3=g(y)$ 中按 $w^2$ 计数，得
$$
 N_y-p=2\Re\{\bar\chi(4)J(\phi,\chi)\eta(g(y))\}.
$$
此式在 $g(y)=0$ 也成立。由 $g$ 偶及归一化 Jacobi 和模长为 1，
$$
 G(p,h)=p^{-1}\sum_y(N_y-p)e(hy/p)
        =2\Re(\xi_p K_p(h)),\qquad
 \xi_p=-\bar\chi(4)J(\phi,\chi)/\sqrt p .
$$
在 $h\ne0$ 上 $|K_p(h)|\le4$。

以下均值 $\mathbf E_p$ 指 $h\in\mathbb F_p^\times$ 上均匀平均。将证明
$$
 \frac12\mathbf E_p|G(p,h)|
 \le\frac{32039}{56250}+o(1).                                       \tag{3}
$$
整个论证对任意 $|\xi_p|=1$ 一致，不用假设各素数的相位分布。

## 2. 几何单值群包含 $\mathrm{SL}_4$

固定辅助素数 $\ell\ne p$，选择到复数的嵌入并作半 Tate 归一化。令 $\mathcal K$ 为 $\mathcal L_{\eta(g)}$ 的加性 Fourier 变换，迹函数为 $K_p$。

**局部事实及文献。** $\mathcal K$ 在 $\mathbb G_m$ 上光滑，几何不可约，逐点纯权 0，秩 4。它在 0 处的惯性像由一个特征值为 $(\omega,1,1,1)$ 的元素生成，$\omega$ 为本原三次单位根。在无穷处所有斜率至多 1。这里逐项说明所用条件。

- 秩一 Kummer 层在 $g$ 的四个不同非零根处驯分歧且无惯性不变量，在无穷处为驯特征 $\eta^{-4}$，其阶为 3。Fourier 变换保持几何简单的中间延拓（以移位后的不可约反常层表述），且本例不可能变成点支集。见 [Laumon 原文 §1.3](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=18) 和 [Fouvry–Kowalski–Michel，第 24 页命题 3.9 证明的前半段](https://arxiv.org/pdf/1405.2293#page=24)。后者所引 Katz 7.9.4 给出秩、光滑开集，变换纯性为通常的纯性定理。本例的四根有非平凡等差关系，**不使用**该命题需要式 (3.3) 的大单值群结论。
- [Laumon，页 159–160，推论 2.3.1.3(i)、命题 2.3.2.1(iii)](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=30) 给出秩 4 和在 0 处的一维消失圈商，惯性不变的核维数为 3。这个商是原层在无穷处的一维局部 Fourier 变换。[页 165–166，命题 2.5.3.1(ii)](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=36) 对非平凡 Kummer 特征的公式说明该商仍为三阶驯特征，所乘 Gauss 因子无分歧。在这个扩张上野惯性平凡，因为其可能的幺幂像既是 pro-$p$ 又在加性 $\ell$ 进群中。驯惯性的拓扑生成元在三维核上恒等，在商上为 $\omega\ne1$，故可对角化且阶为 3。
- [页 161–163，命题 2.3.3.1(iii) 与 §2.4](https://www.numdam.org/item/PMIHES_1987__65__131_0.pdf#page=32) 的稳相分解和上面的 Kummer 公式表明，无穷处来自四个根，每项是秩一驯因子乘线性 Artin–Schreier 因子。原无穷处的驯特征不贡献无穷到无穷部分。因此固定次数张量积及其对偶的导子有与 $p$ 无关的上界。

**群论推导。** 以下都在特征 0 代数闭域上。设 $G$ 是几何单值群的 Zariski 闭包，作用于四维 $V$。记上述三阶伪反射为 $s$。

第一，$G$ 的作用本原。假如有被置换的真直和分块，由不可约性置换传递、各块等维，块数为 2 或 4。在块上的置换不能由 $s$ 产生非平凡作用，因为三循环会使 $\operatorname{rank}(s-1)\ge2$。当 $p>4$ 时，无穷处的野惯性在块上作用也平凡。相应有限覆盖在 0 无分歧，在无穷处至多驯分歧，由 Riemann–Hurwitz 必平凡，矛盾。

第二，当 $p$ 充分大时 $G^\circ$ 不全为标量。否则射影像有限，取其在 $\mathrm{SL}_4$ 中的有限全原像。由 [Jordan 定理](https://arxiv.org/pdf/2603.15813#page=1) 有指数至多固定 $J(4)$ 的阿贝尔正规子群。其共同特征空间被全群置换，本原性迫使该子群为标量。于是射影像阶至多 $J(4)$。取 $p>J(4)$ 后射影像给出 $\mathbb G_m$ 的有限驯连通 Galois 覆盖，其群为循环群。此处亦可对两个分歧点用 Riemann–Hurwitz，得到两端全分歧，驯惯性循环。射影循环的线性像由一个提升及标量组成，不能在四维不可约。

第三，$G^\circ$ 不可约。其幺幂根基在 $V$ 上有非零固定向量，由正规性和 $G$ 不可约性可知根基平凡。因此可完全分解。$G^\circ$ 的等型分量被 $G$ 置换，本原性给出单一等型。如有重数，除已排除的标量情形，只能是二维不可约分量重数 2。此时 $V=U\otimes M$，$G^\circ$ 的线性包络是 $\operatorname{End}(U)\otimes1$，由不可约矩阵代数定理即得。故其正规化子每个元素都形如 $A\otimes B$，因为矩阵代数自同构皆为内自同构，剩余部分属于交换子代数。但两个二阶矩阵特征值的四个两两乘积不能恰有三个 1 和一个 $\omega$，排除。

第四，记 $V=A\oplus B$ 为 $s$ 的一维 $\omega$ 空间和三维固定空间。Lie 代数 $\mathfrak g$ 在 $\mathrm{Ad}(s)$ 下分成块对角、$A\to B$、$B\to A$ 三个特征空间，因 $\omega\ne\omega^{-1}$。设 $W_0\subset B$ 为 $A\to B$ 部分的像之和。块对角部分由括号保持 $W_0$，故 $A\oplus W_0$ 是 $\mathfrak g$ 子模。连通分量不可约，迫使 $W_0=B$。因 $A$ 维数为一，已得全部 $\operatorname{Hom}(A,B)$。取对偶同理得到全部 $\operatorname{Hom}(B,A)$。两者及其括号生成 $\mathfrak{sl}_4$，故 $G\supset\mathrm{SL}_4$。再由 $\det s=\omega$，可知 $G$ 包含全部十二次单位根标量矩阵。

## 3. 固定混合矩

对任意固定 $a,b\ge0$，令 $V$ 为上述标准表示。对
$V^{\otimes a}\otimes(V^\vee)^{\otimes b}$
用 Grothendieck 迹公式和 Deligne 权界，得到
$$
 \mathbf E_p K_p^a\bar K_p^{\,b}
 =\operatorname{Tr}\left(\operatorname{Frob}_p\mid
       (V^{\otimes a}\otimes(V^\vee)^{\otimes b})^G\right)
   +O_{a,b}(p^{-1/2}).                                               \tag{4}
$$
具体地，紧支二阶上同调是几何余不变量作 Tate 扭转，完全可约性使它在去掉扭转后等同于不变量；一阶上同调维数由斜率和秩一致控制，权至多 1。平均除以 $p-1$ 而非 $p$ 的差吸收在误差内。参见 [Fouvry–Kowalski–Michel 第 28 页](https://arxiv.org/pdf/1405.2293#page=28)。因权为零，对偶迹即复共轭。

令 $f^\lambda$ 为形状 $\lambda$ 的标准杨表数，分拆补零到四行，求和只取至多四行。由 [Schur–Weyl 对偶与最高权，Etingof 等 §5.19、§5.22](https://math.mit.edu/~etingof/representationtheorybook.pdf#page=130)，
$$
 M_j=\sum_{\lambda\vdash j}(f^\lambda)^2,\qquad
 C_j=\sum_{\lambda\vdash j} f^\lambda f^{\lambda+(3,3,3,3)}.
$$
因为同次的两个不可约多项式表示限制到 $\mathrm{SL}_4$ 后仅在分拆相同时同构，平衡张量的不变量也被 $\mathrm{GL}_4$ 固定。从而
$$
 \mathbf E_p |K_p|^{2j}=M_j+O_j(p^{-1/2}).
$$
相差 12 次的张量中，对 $\mathrm{SL}_4$ 不变的部分只能由行长全增 3 得到。这整个空间上 $\mathrm{GL}_4$ 按同一特征 $\det^3$ 作用。若该特征在 $G$ 上非平凡，则没有几何不变量。否则算术 Frobenius 在其上按同一模长 1 的数作用。因此存在**与 $j$ 无关**的 $|\theta_p|\le1$，使
$$
 \mathbf E_p K_p^{12}|K_p|^{2j}
       =\theta_p C_j+O_j(p^{-1/2}).                                  \tag{5}
$$
另外，由十二次单位根标量，当 $12\nmid a-b$ 时式 (4) 的主项为零。特别地
$$
 \mathbf E_p G^2=2+O(p^{-1/2}),\qquad
 \boxed{\ \mathbf E_p G^4=12+O(p^{-1/2})\ },\qquad
 \mathbf E_p G^6=120+O(p^{-1/2}).
$$
第四矩已严格排除 $|G|$ 近乎恒等于 $\sqrt2$ 的极端情形。下一节给更强的显式一阶矩节省。

## 4. 十二角平均和有理插值

设 $Z=\xi_p K_p=re^{i\varphi}$。在 $[-4,4]$ 上用固定实多项式一致逼近绝对值函数。展开每个单项式，由式 (4) 对 $12\nmid a-b$ 的消失，得
$$
 \mathbf E_p|\Re Z|=
 \mathbf E_p\frac1{12}\sum_{\omega^{12}=1}|\Re(\omega Z)|+o(1).
$$
先固定逼近精度，再令 $p$ 趋于无穷，最后令精度任意小。故无需随 $p$ 增长的矩估计。

将 $\varphi$ 模 $\pi/6$ 取到 $[0,\pi/6]$，令 $u=\varphi-\pi/12$。十二角平均等于 $c\,r\cos u$，其中 $c=(\sqrt6+\sqrt2)/6<0.644$，由六项余弦直接相加。由 $|\sin(12v)|\le12|\sin v|$ 得
$$
 \cos u\le 1-\frac{1-\cos(12u)}{144}
          =1-\frac{1+\cos(12\varphi)}{144}.
$$
因此上界需控制 $r$ 和 $r(1+\cos(12\varphi))$。

用完全有理数定义两个多项式。取下列整数各除 1000 后**再平方**为插值节点。在每个节点同时匹配函数值和一阶导数。

|多项式|次数上限|目标函数|节点的平方根乘 1000|
|---|---:|---|---|
|$U$|19|$x^{1/2}$|315, 731, 1147, 1557, 1971, 2378, 2758, 3104, 3409, 3672|
|$L$|13|$x^{-11/2}$|1330, 1813, 2268, 2682, 3052, 3377, 3655|

Hermite 余项为偶阶导数乘节点差平方积再除阶乘。第一行的 20 阶导数恒负，第二行的 14 阶导数恒正。故 $r\le U(r^2)$，并且
$$
 r(1+\cos(12\varphi))\ge
 L(r^2)\big(r^{12}+\Re Z^{12}\big).
$$
在零处取连续极限即可。写系数为 $U_j,L_j$，则由 (4)–(5) 所需的两个计算为
$$
 \sum U_j M_j<\frac{8875}{10000},\qquad
 \sum L_j M_{j+6}-\left|\sum L_j C_j\right|>\frac{44}{100}.
$$
[纯 Python 有理证书](verify_moments.py) 逐步增加一个格子得到 $f^\lambda$，用分数高斯消元解出插值系数并代回每个线性条件，以上两式用有理比较直接核验。两值约为 $0.88746210419$、$0.44300434098$。只用分数界，即得
$$
 \mathbf E_p|\Re Z|\le
 \frac{644}{1000}\left(\frac{8875}{10000}-\frac{44}{14400}\right)+o(1)
   =\frac{32039}{56250}+o(1).
$$
这就证明了 (3)。

## 5. 分母平均与整弧积分

为明确模数扭转与误差，重述最后两步。互素 $b,c$ 有
$G(bc,h)=G(b,h\bar c)G(c,h\bar b)$。写 $L_0=\log\log X,\ P=X^{1/L_0^2}$。将 $q=mab$ 分解为 $m$ 包含 2、3 的全部幂与所有指数至少 2 的素幂，剩余无平方因子部分中 $a$ 只含 $p\le P$，$b$ 只含 $p>P$。由 [X.67 素数幂逐层公式](../../phase_10_continuation/proofs/First_Harmonic.md)，
$$
 |G(q,h)|\le M(m)C^{\omega(a)+\omega(b)},\quad
 M(m)=C^{\omega(m)}m^{1/6},\qquad \sum_m M(m)m^{-\sigma}<\infty\quad(\sigma>2/3).
$$
$m>X^{1/10}$ 或 $a>X^{1/10}$ 给 $O_A(X(\log X)^{-A})$。前者在 $m$ 上取 $\sigma=5/6$，后者乘以 $(a/X^{1/10})^{1/\log P}$ 后 Euler 上界中 $\sum_{p\le P}(p^{1/\log P}-1)/p=O(1)$，节省 $\exp(-L_0^2/10)$。

固定其余 $m,a$，保留 $|G(a,h\overline{mb})|$ 并对 $b\bmod a$ 分单位类。写 $Z=X/(ma)$。用 [Shiu 定理的统一表述，Pollack 定理 A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1)，对 $C^{\omega(b)}\mathbf1_{p\mid b\Rightarrow p>P}$ 得每个单位类总权
$$
 \ll\frac{Z}{\varphi(a)\log X}
       \exp\Big(C\sum_{P<p\le Z}1/p\Big)
 \ll \frac{Z}{\varphi(a)\log X} L_0^{O(1)}.
$$
该函数族在素数幂及 $n^\epsilon$ 两个上界中常数统一，且 $a<Z^{3/4}$。随后对单位类求和，CRT 将扭转的绝对值平均精确分成逐素数平均。$p\equiv2\bmod3$ 贡献零，$p\mid h$ 可用 6，其余 $p\equiv1\bmod3$ 的因子由式 (3) 至多为 $2\cdot32039/56250+o(1)$。按 $1/a$ 求和的代价因而是
$$
 \le\exp\left(\sum_{\substack{p\le P\\p\equiv1\bmod3}}
 \frac{2\cdot32039/56250+o(1)}p+6\sum_{p\mid h}\frac1p+O(1)\right)
 \ll_{\epsilon,C_0}(\log X)^{32039/56250+\epsilon}.
$$
这里采用固定模三的素数 Mertens 公式，$1\le|h|\le X^{C_0}$ 时将其素因子按 $\log(3|h|)$ 分段即可控制例外。求和 $M(m)/m$ 并吸收 $L_0$ 的固定幂，完成 (1)。

对式 (2)，在 $\alpha=a/q+t/T^{12}$ 作 X.68 的三维 Poisson。零频由 [X.65](../../phase_10_continuation/proofs/Singular_Series.md) 给 $T\mathfrak S\mathfrak J(W)+O_W(TQ^{-1/6})$。因 $Q/T^4$ 节省幂次，$x,z$ 至少一个非零对偶频的部分可分部积分到任意负幂。仅剩 $y$ 的非零频率，先把分母相同的分子相加，再取绝对值。用 $F$ 代替实坐标 $X$，$F_X\ne0$ 保证关于 $t$ 和 $Y$ 对偶频率的联合 Schwartz 衰减。误差至多常数乘
$$
 T\sum_{q\le Q}\frac1q\sum_{h\ne0}|G(q,h)|(1+T^3|h|/q)^{-A}.
$$
$q\le T^2$ 或 $|h|>T^2$ 用平凡界 $|G|\le q^2$ 和充分大 $A$ 即可。在其余 $X/2<q\le X$ 的二进盒按 (1) 估计，得
$$
 \ll T(\log T)^{-\kappa_*+\epsilon}
       \sum_{h\ge1}(1+T^3h/X)^{-A}
 \ll T(\log T)^{-\kappa_*+\epsilon}\frac{X}{T^3}.
$$
二进求和得 (2)。本法已用尽此处的绝对一阶矩上界。若要改成分母幂次延伸，仍须新的跨模数或跨频率抵消，或者改变求和方式。
