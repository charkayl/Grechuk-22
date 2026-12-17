# 全体模数上 $n^3+2\equiv0$ 的 Weyl 和

本页为独立推导，使用 [Gamma_Cover.md](Gamma_Cover.md) 的中心化二阶矩及 [Heath-Brown Theorem 2](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=3)。因结论涉及一项经典的强误差问题，宜作独立反审。文献背景见 §8。

## 1. 命题

取 $U\ge2,\ U<V\le2U$，$1\le |h|\le U^{.01}$ 为整数。令 $e(t)=\exp(2\pi it)$。则
$$
 \sum_{U<u\le V}\;\sum_{\substack{n\bmod u\\ n^3+2\equiv0\bmod u}}
 e(hn/u)\ll U^{1-1/60000}.
\tag{1}
$$
以下的 $A=U^{1/3},\ R=\lfloor A^{.0001}\rfloor$。式 (1) 遍历所有正整数模数，不要求平方自由、不限制理想类别、也不限定有预先分解的辅助模数。用 $n\mapsto -n$ 可换成 $n^3\equiv2\bmod u$。只取素数模数的和不在本命题之内。

## 2. 根和本原理想

在 $K=\mathbf Q(\theta),\ \theta^3=2$ 中，$\mathcal O=\mathbf Z[\theta]$，类数为 1，基本单位为 $\epsilon_0=1+\theta+\theta^2$。这些输入见 [Welsh §2、§5](https://arxiv.org/pdf/1809.05211#page=4) 和 [HB (2.13)](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=9)。

每个根给出映射 $\theta\mapsto-n$ 到 $\mathbf Z/u\mathbf Z$，核 $J$ 的范数为 $u$。反之，若 $\mathcal O/J$ 的加法群为 $u$ 阶循环群，则 1 的加法阶恰为 $u$，因为环的特征湮灭所有元素。因此自然映射 $\mathbf Z/u\mathbf Z\to\mathcal O/J$ 为同构，$-\theta$ 的像给出唯一的根类。选择唯一的正实生成元 $\alpha$ 满足
$$
 U<u=N\alpha\le V,\qquad
 1\le\alpha/u^{1/3}<\epsilon_0.
\tag{2}
$$
三个嵌入下的大小均 $O(A)$，故 $\alpha=a+b\theta+c\theta^2$ 的三坐标位于某个固定的 $[-C_0A,C_0A]$。记此时只含 (2) 的区域为 $\mathcal R$。

定义
$$
 \alpha^\#=u/\alpha
      =(a^2-2bc)+(2c^2-ab)\theta+(b^2-ac)\theta^2,\qquad
 \mathrm{ct}(\alpha^\#)=\gcd(a^2-2bc,2c^2-ab,b^2-ac).
$$
乘法矩阵的伴随矩阵为乘以 $\alpha^\#$ 的矩阵，其所有项的公因数恰为 $\mathrm{ct}(\alpha^\#)$，因为第一列就是这些坐标，其他项是其整线性组合。由 Smith 标准形，$\mathcal O/J$ 的加法群为循环群当且仅当二阶子式的最大公因数为 1。所以 (1) 恰对应 $\mathcal R$ 中 $\mathrm{ct}(\alpha^\#)=1$ 的点，以下称之为本原点。

## 3. 利用覆盖二阶矩精确重加权

取 [Gamma_Cover.md §1](Gamma_Cover.md) 的乘子
$\gamma_r=r+\theta,\ 1\le r\le R$，及其中的 $Z_r(\alpha),\mu$。$\mu$ 是 $\sum_{m\in\mathcal M}1/m$，有绝对正下界。在 (1) 的和中，将每个点的权 1 换为
$$
 \frac1{\mu R}\sum_{r=1}^R Z_r(\alpha).
$$
由 Cauchy–Schwarz，这使和改变至多
$$
 \frac1{\mu R}\,O(A^{3/2})
 \left(\sum_{|a|,|b|,|c|\le C_0 A}
       \left|\sum_{r\le R}(Z_r(\alpha)-\mu)\right|^2\right)^{1/2}
 \ll A^3/\sqrt R
 \ll A^{3-.00005}.
\tag{3}
$$
这里用的是整盒的二阶矩，任意支集上的有界复权都许可。此后只需对每个 $r$ 固定求和。此时 $Z_r$ 只依赖下面的 $a',b'$，不会妨碍沿 $c'$ 得到抵消。

## 4. 每个 $r$ 的小模部分和异常计数

写
$$
 \gamma=\gamma_r,\quad g=N\gamma=r^3+2,\quad
 \beta=\gamma\alpha=a'+b'\theta+c'\theta^2,\qquad q=(a')^3-2(b')^3.
$$
有 $g\ll A^{.0003},\ |a'|,|b'|,|c'|\le B_0=C_1 A^{1.0001}$，且变换为单射。由 $Z_r$ 的定义，只计 $q\ne0$。定义
$$
 Q=|q|,\quad q_*=\prod_{\substack{p\parallel q\\p\nmid6g}}p,\qquad q_b=Q/q_*.
$$
二者互素。以下剔除 $Q<A^{2.8}$ 或 $q_b>A^{.005}$ 的三元组。对每个固定 $r$，剔除的点数 $\ll A^{3-.00015}$，证明如下。

* 当 $|(a')^3-2(b')^3|<A^{2.8}$，固定 $b'$ 允许的 $a'$ 在长度 $O(A^{2.8/3})$ 的区间内。这由 $|x^3-y^3|\ge |x-y|^3/4$ 得到。故剔除数 $\ll B_0^2 A^{2.8/3}$。
* 记 $q_{\mathrm f}=\prod_{p^e\parallel q,\ e\ge2}p^e$。若 $q_b>A^{.005}$，则 $q_{\mathrm f}\ge q_b/(6g)\gg A^{.0047}$。令 $l=\prod_{p^e\parallel q,\ e\ge2}p^{\lfloor e/2\rfloor}$。有 $l^2\mid q,\ l\ge q_{\mathrm f}^{1/3}\gg A^{.0047/3}$。
* 令 $t=\gcd(a',b')$。若 $t>A^{.0005}$，按 $t$ 直接求和，三元组数至多 $O(B_0^3 A^{-.0005})$。若 $1\le t\le A^{.0005}$，令 $(a_1,b_1)=(a',b')/t$，并取 $l_1=l/(l,t^2)$。逐素因子有 $l_1^2\mid a_1^3-2b_1^3$，且 $l_1\ge l/t^2\gg A^{.0047/3-.0010}$。后者的指数为 $.0005666\ldots$。
* 对每个固定 $t$，写 $B=B_0/t$。若 $l_1^2\mid a_1^3-2b_1^3$，则 $b_1$ 模 $l_1$ 可逆，且 $a_1=w b_1\bmod l_1^2$ 中的 $w$ 至多 $O_\epsilon(l_1^\epsilon)$ 种。对 $p>3$ 用单根提升，对 $p=2,3$ 模 $p^2$ 已无 $w^3=2$ 的根。每个根的本原向量至多 $O(1+B^2/l_1^2)$ 个。确实，非平行两向量的行列式是非零的 $l_1^2$ 倍数，故方向按模 $\pi$ 的间距至少为常数乘 $l_1^2/B^2$，每个方向最多两个本原向量。因 $q\ne0$，有 $l_1\ll B^{3/2}$。累加 $l_1$ 再累加 $t$，并计入 $c'$，至多得到
$$
 \ll_\epsilon A^\epsilon
     \big(B_0^{5/2}+B_0^3 A^{-.0005666}\big).
$$

由 $B_0\ll A^{1.0001}$，以上损失均在所称范围内。这里对每个固定 $r$ 剔除，最后除以 $\mu R$，不会有额外的 $R$ 损失。余下的 $q$ 若 $Z_r>0$，则原来的两个素因子 $p_1,p_2$ 必然都在 $q_*$ 中，因 $q_b\le A^{.005}$。给定 $a',b'$，固定其中一组，写
$$
 q_*=q_0p_1p_2,\qquad
 A^{1.555}\le q_0\ll A^{1.7703}.
\tag{4}
$$
这是由 $A^{2.8}\le Q\ll B_0^3,\ A^{1.23}<p_1p_2\le A^{1.24}$ 得出。

## 5. 小模部分必须保留的相位

定义
$$
 \begin{gathered}
 B'=2(c')^2-a'b',\quad C'=(b')^2-a'c',\\
 E'=2(a')^2c'+4b'(c')^2-4a'(b')^2,\\
 T=-2(b')^2+((a')^2+2b'c')\theta-a'b'\theta^2 .
 \end{gathered}
$$
依 [Gamma_Cover.md §6](Gamma_Cover.md) 的恒等式，
$$
 q\theta+E'=\beta T,\qquad
 (b'-c'\theta)\beta=C'\theta-B',\qquad
 C'E'=-a'b'gu-B'q .
$$
若 $\alpha$ 是 §2 本原点，取根类的任意代表 $n$，有
$n+\theta=\alpha \lambda,\ \lambda\in\mathcal O$。于是 $qn-E'=ju$ 对某个整数 $j$ 成立，且
$$
 q\lambda=j\alpha^\#+\gamma T,\qquad
 jC'\equiv a'b'g\bmod q .
 \tag{5}
$$
第一式由 $q(n+\theta)=ju+\beta T$ 除以 $\alpha$ 即得。第二式用 $u\mid n C'+B'$，将 $C'(qn-E')=q(nC'+B')+a'b'gu$ 除以 $u$ 即得。

有 $(q_*,a'b'g)=1$，因为 $p\mid q_*$ 时 $p>3,\ p\parallel q$，若 $p\mid a'b'$ 将迫使 $p\mid a',b'$。故由 (5)，
$$
 (C',q_*)=1,\qquad j\equiv a'b'g\,\overline{C'}\pmod{q_*}.
$$
在 $q_b$ 上，由于 $\alpha^\#$ 的三个坐标本原，
$$
 j_b\,\alpha^\#\equiv-\gamma T\pmod{q_b\mathcal O}
\tag{6}
$$
有唯一的标量解 $j_b\bmod q_b$。存在性来自 (5)，唯一性由三个坐标的 Bézout 组合得到。模 $q_b=1$ 的相位取 1。写 $\sigma=\operatorname{sgn}(q)$，则完整 CRT 公式为
$$
 e(h n/u)=
 e_{q_b}(\sigma h\,\overline{q_*} j_b)\,
 e_{q_*}(\sigma h\,\overline{q_b} a'b'g\,\overline{C'})\,
 e(h E'/(qu)).
\tag{7}
$$
这里 $e_m(t)=e(t/m)$。与上界筛不同，式 (7) 不能丢掉 $q_b$ 的信息。最后的实相位则可换成 1，每项的误差至多
$O(A^{.03+3.0003-2.8-3})=O(A^{-2.7697})$，对每个 $r$ 累加仍远小于 (3)。

## 6. 在全部格点上延拓相位并施行 Möbius 反演

对 $\mathcal R$ 中一般 $\alpha$，把式 (7) 的前两个因子之积延拓如下。如果 $(C',q_*)>1$，或式 (6) 无唯一解，则取零值。否则用式 (6) 和 (7) 给出的值。所得函数记为 $F_r(\alpha)$，其模至多 1，在本原点与前两因子之积相等。这里余下的所有 $q$ 条件固定 $a',b'$ 后都不随 $c'$ 变化。

用指示函数的恒等式
$$
 \mathbf1_{\mathrm{ct}(\alpha^\#)=1}
    =\sum_{k\mid\mathrm{ct}(\alpha^\#)}\mu_{\rm Mob}(k)
$$
（$\mu_{\rm Mob}$ 为 Möbius 函数），截到 $k\le A^{.005}$。每个 $r$ 的截尾绝对值 $\ll_\epsilon A^{3-.005+\epsilon}$。确实，只需计平方自由的 $k$；若 $k\mid\mathrm{ct}(\alpha^\#)$，则 $k^3\mid N(\alpha^\#)=u^2$，从而 $k^2\mid u$。对固定 $u$ 由 (2) 和理想分解，生成元数不超过范数为 $u$ 的理想数 $\le\tau_3(u)\ll_\epsilon A^\epsilon$，这里 $\tau_3$ 为三重除数函数。因此尾项
$$
 \ll_\epsilon A^\epsilon
      \sum_{A^{.005}<k\le\sqrt{2U}}
       \#\{U<u\le V:k^2\mid u\}
 \ll_\epsilon A^\epsilon(A^{3-.005}+A^{1.5}).
$$
若 $(k,q_*)>1$，截断和中的该项恒为零，因为 $p\mid k,\ p\mid q_*$ 会迫使 $p\mid\beta^\#=\gamma^\#\alpha^\#$ 的所有坐标，特别 $p\mid C'$，从而 $F_r=0$。

固定 $r,k,a',b'$，剩余 $(k,q_*)=1$。把 $c'$ 按模
$$
 L=g q_b k\ll A^{.0103}
$$
分组。条件 $\alpha=\beta\gamma^\#/g\in\mathcal O$、$k\mid\mathrm{ct}(\alpha^\#)$、(6) 的解存在唯一性及 $j_b$ 的值，都由 $c'\bmod L$ 确定。因为先按模 $g$ 判断整性，再将 $\alpha$ 读到模 $q_b k$ 即足够。这些条件无须 $g,q_b,k$ 彼此互素。重要的是 $(L,q_*)=1$。区域 (2) 及生成元坐标的盒条件将 $c'$ 限为有界个实区间的并，这是因为代入线性式后，区域只由固定个数的至多三次一元实多项式不等式决定，实嵌入的两个界可先立方。每个区间内，剩下的和是一次式的模逆和，且 $C'= (b')^2-a'c'$ 在每个 $p\mid q_*$ 上沿该级数仍非常数。

## 7. 两层差分和结论

令 $B_1\asymp A^{1.0001}$ 为每条级数的一个统一长度上界。对式 (7) 的第二因子用 [HB Theorem 2，§5 中 $k=2,D=1$ 的明确写法](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=19)。其模数 $q_*$ 无平方因子，素因子均大于 4，分子为常数 1，分母在每个素因子上为非常数一次式，求和点只取分母可逆者。系数与 $q_0$ 的公因数是 $(q_0,h)$。于是每条级数的和为
$$
 \ll_\epsilon A^\epsilon\left\{
 B_1q_0^{-1/8}(q_0,h)^{1/8}
 +B_1^{3/4}q_0^{1/8}
 +B_1^{3/4}p_1^{1/4}
 +B_1^{1/2}p_2^{1/2}\right\}
 \ll A^{.972}.
$$
这里取 $\epsilon>0$ 足够小。由 (4) 和 $|h|\le A^{.03}$，四项未加 $\epsilon$ 的幂至多
$$
 1.0001-(1.555-.03)/8,\qquad
 .750075+1.7703/8,\qquad
 .750075+.605/4,\qquad .50005+.635/2 .
$$
每个 $r$ 的截断部分，计 $a',b'$ 至多 $O(A^{2.0002})$ 对，$k\le A^{.005}$，每个 $k$ 及每对 $a',b'$ 至多 $O(A^{.0103})$ 条级数。$Z_r$ 在此过程中是同一个有界权，(6) 的小模相位在每条级数上也恒定。合计
$$
 \ll A^{2.0002+.005+.0103+.972}=A^{2.9875}.
$$
加入 §§4–6 的剔除、实相位替换和截尾误差，平均 $r$ 再除以 $\mu$，最后由 (3) 得
$$
 \ll A^{3-.00005}=U^{1-1/60000},
$$
证明 (1)。

该估计对 $V$ 一致。由 Erdős–Turán 不等式，可得任意圆弧 $I\subset\mathbf R/\mathbf Z$ 上
$$
 \#\{(u,n):U<u\le V,\ n\bmod u,\ n^3+2\equiv0\bmod u,\ n/u\in I\}
 = |I|\sum_{U<u\le V}\rho(u)+O(U^{1-1/60000}\log U),
$$
其中 $\rho(u)$ 是根数。截断阶取 $\lfloor U^{.01}\rfloor$，总根数 $O(U)$ 由 §2 的盒计数即可。这里没有断言只取素数模、固定稀薄模数或超出给定范围的频率也满足同一上界。

## 8. 公开背景和可审范围

[Matthew Welsh, Spacing and A Large Sieve Type Inequality for Roots of a Cubic Congruence, 第 1–4 页](https://arxiv.org/pdf/1809.05211#page=3) 讨论了同一三次同余。他说明一般不可约整系数多项式的定性均匀分布早已由 Hooley 证明，同时指出其误差难以用于需要幂节省的问题。Welsh 的主要结果研究二维点 $(n/u,n^2/u)$ 的间距及大筛，并没有给出本页式 (1)。另见 [Distribution of residues of an algebraic number modulo ideals of degree one](https://arxiv.org/abs/2108.05496)，其中研究一次理想及更一般的均匀分布。

[Heath-Brown 原文](https://doi.org/10.1112/plms/82.3.554) 和 [2026 年 Ermoshin 的推广](https://arxiv.org/abs/2602.03642) 以大素因子问题为目标，使用带特殊辅助模数条件的候选。这里对全部模数求和时需要 [多乘子覆盖](Gamma_Cover.md) 和 (3)，并须在 (6) 保留坏模数相位。检索范围内没有找到直接给出 (1) 的已发表定理。这并不足以认定优先权。本页是待独立复核的推导，尤其应核验两乘子的中心化矩、CRT 及本原条件的延拓。
## 9. 同一三次根的一次和二次坐标

取整数 $h_1,h_2$，$0<\max_i|h_i|\le U^{.01}$。用与 (1) 相同的上界，
$$
 \sum_{U<u\le V}\sum_{\substack{n\bmod u\\ n^3+2\equiv0\bmod u}}
       e\left(\frac{h_1 n+h_2 n^2}{u}\right)
 \ll U^{1-1/60000}.
\tag{8}
$$
证明只需在上述步骤中改变 §5 的相位和 §7 的公因数界。以下将 $a',b',c'$ 暂写成 $a,b,c$，仍有 $\beta=a+b\theta+c\theta^2$，$N\beta=gu$。定义
$$
 H=4ac^2-4a^2b+4b^2c,\qquad
 T_2=2ab-2(b^2+ac)\theta+a^2\theta^2,\qquad A_0=a^2-2bc.
$$
直接展开可得
$$
 q\theta^2-H=\beta T_2,\qquad C'H=-a^2gu+qA_0 .
\tag{9}
$$
在模 $J=(\alpha)$ 下有 $n^2=\theta^2$，故 $q n^2=H+j_2 u$，且
$$
 q\frac{n^2-\theta^2}{\alpha}=j_2\alpha^\#-\gamma T_2.
$$
又 $C'\theta^2\equiv A_0\bmod J$，理由是
$\theta^2 C'-A_0$ 模 $J$ 等于 $\theta B'-A_0$，而
$$
 B'\theta-A_0=(c\theta^2-a)\beta.
$$
所以 $u\mid C'n^2-A_0$。由 (9) 得
$$
 j_2 C'=q\,\frac{C'n^2-A_0}{u}+a^2g.
$$
记 $j=j_1$ 为 §5 的变量，$J_h=h_1j_1+h_2j_2$。小模相位由
$$
 J_h\,\alpha^\#\equiv\gamma(-h_1T+h_2T_2)\bmod q_b\mathcal O
$$
中的唯一标量解确定。大模相位的系数改为
$\sigma \overline{q_b}\,a g(h_1 b+h_2 a)$，仍乘 $\overline{C'}$。实相位为 $e((h_1E'+h_2H)/(qu))$，仍可按同一误差略去。

现在 $p\mid q_0$ 且 $p\mid h_1 b+h_2 a$ 时，由 $a^3\equiv2b^3,\ p\nmid b$ 得 $p\mid h_1^3+2h_2^3$。因 $q_0$ 平方自由，公因数至多
$$
 |h_1^3+2h_2^3|\le 3A^{.09}.
$$
此整数非零，因为 $\sqrt[3]2$ 是无理数，且频率向量非零。§7 的第一项指数至多 $1.0001-(1.555-.09)/8$，仍小于 .972。其他项完全不变，(8) 得证。

## 10. 无频主项、矩形计数和已有定性结果

以 $u\in(U,V]$ 的根总数记为 $N(U,V)$。有常数 $c_K>0$ 使
$$
 N(U,V)=c_K(V-U)+O_\epsilon(U^{2/3+\epsilon}).
\tag{10}
$$
一个直接证明仍用 §2 的生成元。在原坐标中，$\mathcal R$ 的体积为 $\mathcal V(V-U)$，其中 $\mathcal V>0$ 是将范数范围换成 $0<N\alpha\le1$ 后的体积。这来自三维齐次缩放，区域有界且有内点。设 $r(k)$ 为 $\alpha^\#\equiv0\bmod k$ 的三元组类数。它乘性，且 $p>3$ 时 $r(p)\le3p$，因为 $\mathcal O/p$ 是有限域的直积，乘法矩阵秩至多 1 时至多一个一次分量可非零。$2,3$ 处用有限常数界。每个素数都有 $r(p)<p^3$，因为 $\alpha=1$ 不合条件。

对每个 $k\le A$ 的固定剩余类，格点数为 $\operatorname{vol}(\mathcal R)/k^3+O((A/k)^2)$。确实，平行于各坐标轴的截面均由有界个区间组成。依次以 $k^{-1}\int$ 替换每一坐标的格点和，每次的单条直线误差为 $O(1)$，另外两坐标的总量至多常数乘 $(A/k)^2$。按 §6 截断 Möbius 和于 $A$，由 $r(k)\ll_\epsilon k^{1+\epsilon}$（平方自由 $k$）得格点总误差 $O_\epsilon(A^{2+\epsilon})$。§6 的截尾改为 $O_\epsilon(A^{2+\epsilon})$，主项级数尾亦然，故
$$
 c_K=\mathcal V\prod_p(1-r(p)/p^3)>0 .
$$

由 (8)、(10) 及二维 Erdős–Turán–Koksma 不等式，对任意两个圆弧 $I,J\subset\mathbf T$ 有
$$
 \#\{(u,n):U<u\le V,\ n\bmod u,\ n^3+2=0\bmod u,\
    (n/u,n^2/u)\bmod1\in I\times J\}
 =
 c_K(V-U)|I||J|+O(U^{1-1/60000}\log^2 U).
$$
这里截断仍取 $\lfloor U^{.01}\rfloor$，二维频率的权为
$(\max(1,|h_1|)\max(1,|h_2|))^{-1}$，其总和为 $O(\log^2 U)$。

已有的定性均匀分布可以由 [Chunlin Wang, Theorem 1.2](https://arxiv.org/pdf/2108.05496#page=3) 推出。对固定非零整数向量，取代数整数 $-h_1\theta+h_2\theta^2$，它因 $1,\theta,\theta^2$ 线性无关而为无理数。在 §2 的一次理想上其剩余类就是 $h_1n+h_2n^2$。逐向量用该定理再用二维 Weyl 判据即可。这里不需把 $n,n^2$ 看作两个判别式互素的独立多项式之根。[Welsh 的二维间距与大筛](https://arxiv.org/pdf/1809.05211#page=1) 直接涉及同一根的两个坐标，方向与本页的低频幂次界不同。另有 [三次同余格及 $\mathrm{SL}_3$ 交点分布](https://arxiv.org/pdf/2509.00898#page=5) 的全实域设定，$\mathbf Q(\sqrt[3]2)$ 有两个非实嵌入，不能直接援引其全实域命题。
