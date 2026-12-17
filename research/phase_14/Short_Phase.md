# 固定目标 8 的短频平方检测

**无条件定理，所得是检测公式。** 令 $T\to\infty$，
$$
 \mathcal B=\{(x,y)\in\mathbb Z^2:-T^4\le x\le -T^4/2,\quad T^3/2\le y\le T^3\},
 \quad D=y^4-4x^3+8,\quad Y=T^6 .
$$
在本盒 $Y/2\le\sqrt D\le3Y$。取 $P=T^2,\ J=\lfloor P/(\log T)^9\rfloor$。存在下文显式定义、仅依赖 D 的同余权 $0\le W(D)\le1$ 和实偶三角多项式 $K(t)=\sum_{|h|\le H}b_he(ht)$，使
$$
 H\ll T^4(\log T)^{10},\qquad |b_h|\le b_0\asymp J/Y,\qquad
 \sum_{\mathcal B}W(D)\asymp |\mathcal B|/J .
$$
写 $Z=b_0\sum_{\mathcal B}W(D)$ 和
$$
 R=2\Re\sum_{1\le h\le H}b_h\sum_{\mathcal B}W(D)e(h\sqrt D).
$$
则
$$
 Z\asymp T,\qquad Z+R=\sum_{\mathcal B,\ D=\square}W(D)+O(T^{-50}).
 \tag{1}
$$
每个组成 W 的筛只询问 $O(\log T)$ 个 $p\asymp T^2$ 的平方剩余表，允许检查至 J 的偏移。它们的乘积最坏为 $\exp(O(\log^2 T))$，绝不能在此模数上假定原盒已均匀。这里压缩的是平方根相位的最高频率，不是总算术复杂度。对真实计数只用右侧有权和不超过 $N(T)$，不假定所有平方都有正权。

## 一、同余权的选择和质量

令 $\mathcal P=\{p\in[P,2P]:p\equiv2\bmod3\}$，$L=\#\mathcal P\asymp P/\log P$，用固定等差数列素数定理。设
$r=\lceil\log_2(8J)\rceil$。独立有放回均匀抽 r 次素数。在每次抽到的素数处 D 都须为平方剩余（含零），且对每个 $1\le |j|\le J$，至少有一次使 $D-j$ 为非平方剩余。W(D) 定义为通过概率，即有限平均，无需随机性假设。任意单次抽样组的允许类两两相隔大于 J，因任一通过值附近不能有另一个通过值。

记 $\chi_p$ 为 Legendre 符号，零取零。对下列任一族 $f_p(s)$
$$
 \chi_p(s),\qquad \chi_p(s-j),\qquad \chi_p(s)\chi_p(s-j)
$$
其模 p 平均 $\mu_p$ 分别为 $0,0,-1/p$。第三式因 $p>|j|$，数 $w^2=s(s-j)$ 的解可配方成两个因子乘积为 $j^2$，有 $p-1$ 对。对任意固定 y，且 $\mathcal B_y$ 是本盒 x 区间，有
$$
 \frac1{\#\mathcal B_y}\sum_{x\in\mathcal B_y}
 \left|\frac1L\sum_{p\in\mathcal P}(f_p(D)-\mu_p)\right|^2
 \ll L^{-1}+P/T^4 .
 \tag{2}
$$
**证明要点。** 不能对不同素对分别以周期 $pp'$ 粗截断。作为 x 的函数，每个被中心化的项模 p 均值为零，因 $x^3$ 置换 $\mathbf F_p$。展开为模 p 的非零加性 Fourier 级数，系数平方和至多 1。不同频率 $a/p$ 在圆上两两距离至少 $1/(4P^2)$。加性大筛给左边
$\ll(1+P^2/T^4)/L$。在 $P=T^2$ 时这就是 (2)。亦可直接把平方和用长度 $O(T^4)$ 的非负光滑大权覆盖，Poisson 后按间距对每行求和得有界算子范数。此处使用 $P=T^2$，不主张任意更大的 P 都有 (2)。

取 $\epsilon=(\log T)^{-2}$。由 (2) 和 Chebyshev，不计 $O((\log T)^5/P)$ 比例的样本，就有第一族素数均值绝对值不超过 $2\epsilon$。三族及全部 j 同时如此，仅需舍掉 $O(J(\log T)^5/P)=o(1)$ 的样本。由于 $D,D-j$ 正且为 $O(T^{12})$，各只有有界个 $\mathcal P$ 中的素因子。由
$\mathbf1_{s\ {\rm QR}\bmod p}=(1+\chi_p(s)+\mathbf1_{p\mid s})/2$，
第一族的好样本有单次通过 D 的概率 $a=1/2+O(\epsilon)$。全好样本对每个 j 有单次同时通过 $D,D-j$ 的概率 $a_j=1/4+O(\epsilon)$。于是
$$
 W(D)\le a^r,\qquad W(D)\ge a^r-\sum_{1\le|j|\le J}a_j^r .
$$
因 $r\epsilon=o(1)$，全好样本的下界为
$2^{-r}(1-o(1)-2J\,2^{-r}(1+o(1)))\gg1/J$。
上界只需第一族好，余者以 1 控制，总异常比例 $O((\log T)^5/P)=o(1/J)$。对各 y 一致，得所需质量。此处不要求高阶独立同余分布。

## 二、三角多项式

若 $W(D)>0$ 且 D 非平方，令 m 为离 $\sqrt D$ 最近的整数。必有 $|D-m^2|>J$，故
$\|\sqrt D\|>J/(7Y)$。令 $a=J/(32Y)$，$M=\lceil 4/a\rceil,\ k=\lceil100\log T\rceil$，在 $\mathbf R/\mathbf Z$ 上取
$$
 G(t)=\left|M^{-1}\sum_{l=0}^{M-1}e(lt)\right|^{2k},\qquad
 K=\mathbf1_{\|t\|\le a}*G\big/\int G .
$$
这是非负、至多为 1、次数 $H=k(M-1)$ 的实偶三角多项式，$b_0=2a$。当 $\|t\|\ge a$ 时 $G(t)\le(2Ma)^{-2k}\le8^{-2k}$，而 $\int G\gg1/(Mk)$，后者只需在 $|t|\le1/(100Mk)$ 上取实部下界后乘方。故 $K(0)=1+O(T^{-100})$，在 $\|t\|\ge2a$ 上 $K(t)=O(T^{-100})$。对全盒相加得 (1)。

## 三、与存在性目标的距离

在任意无界尺度列只须 $R\ge-Z+T^{-10}$ 即有无穷多整数点，因为 x 支集逃逸。若 $\limsup R/Z>-1$，则有子序列线性下界，结合 XII.5 即稠密。尚未证明任一条件。

尤其须防止以下误用。全好样本往往被当作优质样本，但它的第一族检测恰排除了全部平方。以全好样本单独算，同样的零频阶成立，非零项却必为负零频加可忽略量。事实上任何平方 D 都落在第一族异常集中，因素数均值为 $1-O(1/L)$。故删除全部真点后本定理的质量估计完全不变。在非零频率估计中丢掉这部分异常，原则上足以丢掉全部答案。
