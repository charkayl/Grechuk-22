# 大盒中的平方根小数部分，由除子重分配得到成组抵消

**初版保留为反例。** 以下 (5) 的选择使得每个调整后的 $\Delta_U$ 都有一个额外的非平方素位，见 §7。故该版专门说明近似和低频抵消也可以发生在全假集合。若要让强制素位全部相容，须按 §7 末的方式改动两条级数。

以下使用 [增添同余的粗除子证明](Irving_AP.md) §§2–6。基本做法是先限制一个随 $n/u$ 变化的较慢相位，再用平方因子重分配产生许多试验。这样可以对较快的相位取全体实数上的一致结论，无需把两种相位假设成相互独立。

## 1. 结论与边界

固定
$$
 \delta=1/321,\qquad \delta<\lambda<2\delta,\qquad
 \vartheta=1+\lambda,\qquad 0<\nu<1/2,\qquad
 Z=(\log X)^\nu.
$$
对一切充分大的 $X$，存在 $X^{1-o(1)}$ 个不同的 $X<n<2X$，每个均满足 $120\mid n$ 且有一批不同的正除子 $U\mid n^3+2$。写
$$
 \Delta_U=(n^3+2)/U-U,\qquad
 M=120\prod_{5<p\le Z} p .
$$
可以同时保证以下性质。

1. $M\mid n,\ U\equiv1\bmod M,\ \Delta_U\equiv1\bmod M$，故 $\Delta_U$ 在所有 $p\le Z$ 处为单位平方。所有 $U=X^{\vartheta+o(1)}$，且共同具有一个原始粗除子 $u$，满足
$$
 X^\vartheta<u<2X^\vartheta,\qquad P^-(u)\ge X^\delta,\qquad
 \exists\ \text{素数 }k\mid u,\ X^{3\delta}<k\le X^{4\delta}.
$$
具体地 $U=u d^2,\ d=X^{o(1)}$。调整后的 $U$ 一般有小素因子。
2. 记这批 $U$ 为 $\mathcal U_n$。有 $\#\mathcal U_n\ge\exp(4Z)$。若 $1\le|h|\le\exp(Z)$，则
$$
 \left|\frac1{\#\mathcal U_n}\sum_{U\in\mathcal U_n}
 e\left(h\sqrt{\Delta_U}\right)\right|\le\exp(-Z),
 \qquad
 \left|\frac1{\#\mathcal U_n}\sum_{U\in\mathcal U_n}
 e\left(h\sqrt{\Delta_U}/M\right)\right|\le\exp(-Z).
\tag{1}
$$
3. 每个 $n$ 均有至少 $\exp(Z)$ 个不同的 $U$ 配有 $y>0,\ y\equiv1\bmod M$，使
$$
 |\sqrt{\Delta_U}-y|<\exp(-Z).
\tag{2}
$$
还能把差限定在 $(e^{-Z}/4,e^{-Z}/2)$ 或其负区间。因此本结论允许所选试验都没有真平方。要单靠整数间距得到真点，仍需达到 $O(X^{-1+\lambda/2+o(1)})$ 的更细尺度并控制常数。

$\vartheta=1+\sqrt2/321$ 可用。对 §7 修复后的候选，若有无穷多个不同的 $n$ 给真平方，因 $\log U/\log n\to\vartheta$，则和 [XIII.24](../Rough_Square_Test.md) 一样可推出 Zariski 稠密。式 (1) 按同一个 $n$ 的不同试验平均，未断言在任取的单个原始粗除子上都有相应估计。

## 2. 准备可重分配的平方因子

取常数
$$
 0<\alpha<1,\qquad 0<\beta<1/2,\qquad
 \nu<\alpha\beta,\qquad 0<\gamma<(1-2\beta)/10.
$$
令
$$
 P=(\log X)^\alpha,\qquad k_0=\lfloor P^\beta\rfloor,\qquad
 Y=(2P)^{k_0}.
$$
则 $\log M=O(Z)=o(\log Y)$，而 $\log Y=o(P)$。

取素数 $p_*\equiv-1\bmod M$ 且 $p_*\ll M^{O(1)}$，可用 [Linnik 定理，Lê 与 Spencer 引理 5](https://www.math.ksu.edu/~cvs/le_spencer-intersective.pdf#page=8)。这里只用最小素数的某个固定幂上界。因此 $\log p_*=o(\log Y)$，且该素数为 $2\bmod3$。

令 $\mathcal P$ 是 $P<r\le2P$ 中所有 $r\equiv2\bmod3$ 的素数，剔除 $p_*$ 及 $M$ 的素因子。由模 3 的素数定理，$\#\mathcal P\gg P/\log P$。令 $L=\prod_{r\in\mathcal P}r$，故 $\log L=O(P)$。令 $a$ 跑过 $\mathcal P$ 中任意 $k_0$ 个不同素数的乘积，这些 $a$ 全都不同且 $a\le Y,\ a\mid L$。按模 $M$ 分组，保留元素最多的一个类 $a_0$，记所留集合为 $\mathcal A$，大小 $N_0$。于是
$$
 N_0\ge \frac1M\binom{\#\mathcal P}{k_0}
 \ge Y^{1-\beta-o(1)}.
\tag{3}
$$
最后一步由 $\binom{s}{k}\ge(s/k)^k$，以及 $\log(\#\mathcal P/k_0)=(1-\beta+o(1))\log P$。

取 $Q=p_*^s$ 为首个满足 $Q^3\ge Y^{3+2\gamma}1000$ 的正幂，并令
$$
 R=\left\lceil\frac{P\log P}{\log Y}\right\rceil,\qquad
 D=L Q^R.
$$
有
$$
 Q=Y^{1+2\gamma/3+o(1)},\qquad
 \log D=O(P\log P)=o(\log X),\qquad
 Q^2\equiv1\bmod M .
\tag{4}
$$
以下只用 $d=aQ^j$（$a\in\mathcal A,\ 0\le j<R$），故 $d\mid D,\ d^2\equiv a_0^2\bmod M$。对每个 $r\mid D$ 的素因子，$r>3,\ r\equiv2\bmod3$。因此立方映射是模 $r$ 的置换，$n^3\equiv-2\bmod r$ 的根是单根，可提升到所有幂。故只需给 $n$ 指定一个模 $D^2$ 的类即可强制 $D^2\mid n^3+2$。同时 $(D,M)=1$，可指定
$$
 n\equiv0\bmod M,\qquad
 u\equiv a_0^{-2}\bmod M,\qquad u\equiv1\bmod D^2 .
\tag{5}
$$
这两项给出 $n,u$ 各自模 $m_*=MD^2=X^{o(1)}$ 的一条级数，并保证 $(u,D)=1$。

## 3. 一致于快相位的分支计数

在 $\mathbf T=\mathbf R/\mathbf Z$ 上，对 $1\le h\le Y^\gamma$ 定义
$$
 S_h(U,V)=\frac1{N_0}\sum_{a\in\mathcal A}
 e\big(h((L/a)U-a^3V)\big).
$$
本节 $U,V$ 暂作圆群变量。将证明存在集合 $\mathcal B\subset\mathbf T$，由长度 $Q^{-3R}$ 的标准相邻小格的某个子集组成，测度 $o(1)$，使每个 $V\notin\mathcal B$ 都有下列性质。任取实数 $F$，总存在 $0\le j<R$，对所有上述 $h$ 同时满足
$$
 \left|S_h\left(\frac{F}{LQ^j}, Q^{3j}V\right)\right|
        \le Y^{-\gamma}.
\tag{6}
$$
这里没有假定 $F$ 与 $V$ 之间有任何独立性。

**单步四次矩。** 固定 $U$ 及 $h\ne0$，直交展开给出
$$
 \int_{\mathbf T}|S_h(U,V)|^4\,dV
 \le N_0^{-4}
 \#\{a_1^3+a_2^3=a_3^3+a_4^3:\ a_i\in\mathcal A\}
 \le N_0^{-2}Y^{o(1)} .
\tag{7}
$$
固定前两项的和 $T>0$，则 $a_3+a_4\mid T$。给定这个和，积也由 $T$ 唯一确定，故有序对至多 $2\tau(T)$ 个。这里 $T\le2Y^3$，用标准除数上界即可。此步对 $U$ 和非零整数 $h$ 完全一致。

**单步数字。** 把 $V$ 分为 $Q^3$ 个半开等长小格。对固定 $U$，若某小格左端点 $v$ 对某个 $1\le h\le Y^\gamma$ 有 $|S_h(U,v)|>Y^{-\gamma}/2$，称此数字坏。由于
$$
 |S_h(U,V)-S_h(U,v)|\le 2\pi |h|Y^3|V-v|
      <Y^{-\gamma}/100
$$
对同格成立，每个坏格的整个内部都存在该 $h$ 且模值超过 $Y^{-\gamma}/3$。由 (7) 及对 $h$ 作并集上界，坏数字占比至多
$$
 \pi_* = Y^{-2+2\beta+5\gamma+o(1)}.
\tag{8}
$$
其中 $4\gamma$ 来自四次矩不等式，另 $\gamma$ 来自频率个数。

**离散化未知的整条分支。** 取 $H=\lceil1000 L Y^{2\gamma}\rceil$。给定 $F$，只须把末端值
$U_{R-1}=F/(LQ^{R-1})\bmod1$
取到步长 $1/(H Q^{R-1})$ 的网格上。早先的所有值由
$U_j=Q^{R-1-j}U_{R-1}\bmod1$
恢复。设网格产生的值为 $\widetilde U_j$，则
$$
 \|U_j-\widetilde U_j\|\le H^{-1},\qquad
 |S_h(U_j,V)-S_h(\widetilde U_j,V)|
       \le 2\pi |h|L/H<Y^{-\gamma}/100.
$$
所以若在某个 $j$ 上 $Q^{3j}V\bmod1$ 的首个 $Q^3$ 进制数字对 $\widetilde U_j$ 是好数字，则实际的 $U_j$ 对所有 $h$ 均满足 (6)。

对一条固定的网格路径，$Q^{3j}V$ 的这些首数字按 $j=0,\ldots,R-1$ 恰为 $V$ 的前 $R$ 位。用半开小格约定，所有长度 $R$ 的数字串都占长度 $Q^{-3R}$ 的格。因此对这条固定路径，全部数字均坏的 $V$ 所占测度至多 $\pi_*^R$。对所有网格路径取并，得到 $\mathcal B$，并有
$$
 |\mathcal B|\le H Q^{R-1}\pi_*^R,\qquad
 \log |\mathcal B|\le O(P)
    + R\log Y\left(-1+2\beta+\tfrac{17}{3}\gamma+o(1)\right)
    \longrightarrow-\infty .
\tag{9}
$$
这里 $R\log Y\ge P\log P$。式 (9) 消除了未知 $F$ 的所有依赖。独立数字的计数仅在整个圆群的 Lebesgue 测度下使用。下一节另证能在算术候选中避开 $\mathcal B$。

## 4. 用大盒粗除子筛避开慢相位坏集

回到 [Irving_AP.md](Irving_AP.md) 的字母，取其单盒尺度 $A^3=X^\vartheta$。本节只在引用该文时用 $a,b,c$ 表示三次域生成元的三个系数，它们与 §2 的除子字母无关。因为 $\delta<\lambda<2\delta$ 固定，充分大的 $X$ 时该盒满足原文区间要求。由原盒 (3) 直接代入，
$$
 X^\vartheta<u<1.1X^\vartheta.
$$
记
$$
 r=n/u,\quad x=X^\lambda r,\qquad
 V=\frac{1}{2M r^{3/2}}=\frac{X^{3\lambda/2}}{2M x^{3/2}}.
\tag{10}
$$
令 $x$ 限于 $(1.2,1.4)$，自动有 $X<n<2X$。选非零光滑 $0\le\psi\le1$ 支于这个区间。对 §3 的各个好格（长度 $Q^{-3R}$，不在 $\mathcal B$ 中），分别把同一个非零光滑 $0\le w\le1$ 从 $(0,1)$ 仿射缩放到格内，支集严格处于格内。在其余各处取零，这给出周期函数 $G$，满足
$$
 \int_{\mathbf T}G\gg1,\qquad
 \|G^{(i)}\|_\infty\ll_i Q^{3Ri}=X^{o(1)}
 \quad(i\ \text{固定}).
$$
所用权为
$$
 \Phi(x)=\psi(x)\,G\!\left(\frac{X^{3\lambda/2}}{2M x^{3/2}}\right).
$$
于是 $0\le\Phi\le1$，且
$$
 \widehat\Phi(0)\gg1,\quad
 \sup|\Phi^{(i)}|\ll_i X^{3i\lambda/2+o(1)} .
\tag{11}
$$
对积分下界，可在 $\psi$ 有正下界的一个固定小区间内换到变量 $V$，导数绝对值 $\asymp X^{3\lambda/2}/M\to\infty$，计完整周期即可。

现证明至少 $X^{1-o(1)}$ 个不同的 $n$ 可配到满足 §1 所列原始粗度和素因子条件的 $u$，使模 $m_*$ 的两条级数及 $\Phi(X^\lambda n/u)>0$ 同时成立。为免把变化的测试函数当成固定权使用，以下重算 Poisson 误差。

**零频。** 由 $6\mid m_*$，直接在 [同余证明](Irving_AP.md) §2 取模数 $m_*$，为 (5) 的 $u$ 模类选一个可用的生成元三元组模类即可。设 $n_*\bmod m_*u$ 是 $n$ 的 CRT 类，则精确有
$$
 \sum_{n\equiv n_*\bmod m_*u}\Phi(X^\lambda n/u)
   =\frac1W\sum_{h\in\mathbf Z}
       \widehat\Phi(h/W)\ e(h n_* /(m_*u)),\qquad
 W=m_*X^\lambda.
\tag{12}
$$
这一变换的关键是 Fourier 系数与具体的 $u$ 无关。零频的主项求和于是与 [同余证明](Irving_AP.md) §4 只差把 $u^{-1}$ 换成 1。具体地，积分 $I(a,b)$ 换为 $.01A$，每条级数的计数误差 $O(A^{-3})$ 换为 $O(1)$。在同一组带符号的下界筛权下
$$
 \sum_{a,b,c}\sum_{K\mid J}\Lambda(J/K)
 \gg \frac{A^3}{m_*^3\log X},
$$
因误差 $O_\epsilon(A^2 X^{7\delta+\epsilon})$ 可以忽略。乘 (11) 的 $\widehat\Phi(0)/W$，零频贡献 $\gg X/(m_*^4\log X)$。此处直接重算，避免用有符号和作单调比较。

**非零频。** 对固定足够小的 $\epsilon_0>0$，截断到
$0<|h|\le H_1=W X^{3\lambda/2+\epsilon_0}$。
由 (11) 任意固定次数分部积分，截尾可取任意幂小。式 (12) 中的模相位与 [同余证明](Irving_AP.md) 式 (8)–(10) 完全相同，只须把该文模数 $M$ 替为 $m_*$。剩下的实相位为 $e(h E/(m_*q u))$，其对 $c$ 的总变差
$$
 \ll |h|/(m_* A^3)
 \ll X^{-1+3\lambda/2+\epsilon_0}.
$$
特别地可用一致有界的部分求和代价。

在同余证明式 (11) 中保留 $(q,h)^{1/8}$ 即可，因为 [Heath-Brown Theorem 2 在 §5 的形式](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=19) 只有第一项出现公因数，且只有 $1/8$ 次。原来的 $h$ 求和现以 Cauchy–Schwarz 代替，得到
$$
 \frac1W\sum_{0<|h|\le H_1}
 |\widehat\Phi(h/W)|(q,h)^{1/8}
 \le\frac1W
 \left(\sum_h|\widehat\Phi(h/W)|^2\right)^{1/2}
 \left(\sum_{0<|h|\le H_1}(q,h)^{1/4}\right)^{1/2}
 \ll X^{3\lambda/4+\epsilon_0/2+o(1)}.
\tag{13}
$$
第一括号内之和等于 $W\int|\Phi|^2\ll W$，由长度 $W$ 的周期延拓和 Parseval 得到，延拓的相邻支集不交。第二括号内之和至多 $2H_1\sum_{d\mid q}d^{-3/4}\ll H_1X^{o(1)}$。此处公因数阶数、开方及 $W$ 归一化都影响能否压过主项。

其余 $a,b,K,\mathfrak d,s$ 求和完全沿用 [同余证明](Irving_AP.md) §5 的 (11)–(12)。四项短和界、级数步长和因子 $q_1,q_2$ 的要求均不变。总误差至多
$$
 O_\epsilon\left(m_*^{-5/2}X^{\xi+3\lambda/4+\epsilon}\right),
 \qquad
 \xi=\frac{1+2\delta}{3}\left(3-\frac1{14}+\frac\delta2\right)
       +\frac{7\delta}{2}.
$$
这里 $\epsilon_0$ 先取小再吸收入 $\epsilon$。因为
$$
 1-\xi-3\lambda/4>1-\xi-3\delta/2>0.00162,\qquad
 m_*=X^{o(1)},
$$
零频下界成立。用同余证明 §6 的逐点筛权和重数界转为不同 $n$ 的计数，得到所声称的 $X^{1-o(1)}$。对这些 $n$，各选一个满足全部条件的原始 $u$。由 $\Phi>0$，(10) 的 $V\bmod1$ 必在 §3 的好格内。

## 5. 从试验和回到实际平方根

固定上节的 $n,u$，令
$$
 A_*=\sqrt{(n^3+2)/u}\asymp X^{1-\lambda/2},\qquad
 B_*=\frac{u}{2 A_*}.
$$
对 §2 的一切 $d\mid D$，由 (5) 有 $u d^2\mid n^3+2$。这里保留 $d=aQ^j$ 的那些 $d$。因 $d=X^{o(1)}$，一致有
$$
 \begin{aligned}
 \sqrt{\Delta_{u d^2}}
 &=\sqrt{A_*^2/d^2-u d^2}\\
 &=\frac{A_*}{d}- B_* d^3
      +O(u^2 d^7/A_*^3)\\
 &=\frac{A_*}{d}-\frac{d^3}{2r^{3/2}}
      + O(X^{-1+7\lambda/2+o(1)}).
 \end{aligned}
 \tag{14}
$$
最后一步还用到了
$B_*=(2r^{3/2})^{-1}(1+2/n^3)^{-1/2}$，其替换误差更小。展开前 $u d^4/A_*^2\ll X^{-1+2\lambda+o(1)}=o(1)$，所以所有根均为正实数。

对 $F=A_*/M,\ V=1/(2M r^{3/2})$ 使用 (6)，取其中一个 $j$。现在令
$\mathcal U_n=\{u a^2 Q^{2j}:a\in\mathcal A\}$。
这些除子两两不同，由 §2 知其模 $M$ 均为 1。由 (14)，
$$
 \frac{\sqrt{\Delta_{u d^2}}}{M}
 = (L/a)\frac{F}{LQ^j}-a^3 Q^{3j} V
        + O(X^{-1+7\lambda/2+o(1)}).
$$
乘以 $1\le h\le Y^\gamma=X^{o(1)}$ 后该误差仍为固定幂小。因此式 (6) 给出比 (1) 更强的估计
$$
 \sup_{1\le|h|\le Y^\gamma}
 \left|\frac1{N_0}\sum_{U\in\mathcal U_n}
 e(h\sqrt{\Delta_U}/M)\right|\le 2 Y^{-\gamma}.
\tag{15}
$$
由于 $M e^Z=Y^{o(1)}$，取频率 $h$ 和 $Mh$ 即得 (1)。

最后固定非零光滑 $0\le w_1\le1$ 支于 $(-1,1)$，也可支于 $(1/4,1/2)$ 或负的对应区间。置 $\epsilon_1=e^{-Z}/M=Y^{-o(1)}$。对各 $U$ 考察
$$
 \sum_{y\equiv1\bmod M}w_1(e^Z(\sqrt{\Delta_U}-y)).
$$
至多一个 $y$ 有贡献。在 $(\sqrt{\Delta_U}-1)/M$ 上按周期 1 展开，系数为 $\epsilon_1\widehat w_1(h\epsilon_1)$，绝对和 $O_{w_1}(1)$。因 $Y^\gamma\epsilon_1=Y^{\gamma-o(1)}$，高于 $Y^\gamma$ 的尾为任意 $Y$ 幂小，余下非零频由 (15) 合计 $O(Y^{-\gamma})=o(\epsilon_1)$。零频即 $\widehat w_1(0)\epsilon_1$，故每个 $n$ 有
$\gg N_0 e^{-Z}/M\ge\exp(Z)$
个不同的试验满足 (2) 和相应符号条件，证明完成。

## 6. 尚缺的估计

在本页中，原始 $u$ 可以取自三个系数同阶的整盒，快相位 $A_*$ 可以任意依赖于模逆。由 $V$ 的足够多位数字得到统一于 $A_*$ 的试验组，是规避这种依赖的原因。每个 $n$ 的试验组由其实际数据选定，(15) 是在所选组上同时控制低频。没有断言所有原始 $u$ 或任意单个试验满足同样的估计。

$D^2\mid n^3+2$ 的代价和 (4) 的网格复杂度目前都要保持为 $X^{o(1)}$。因而这条路线给出的有效频率 $Y^\gamma$ 仍为 $X^{o(1)}$。需要判定真平方时，相位宽度须下降到 $\asymp X^{-1+\lambda/2+o(1)}$ 或用新的算术信息补偿。特别地，不能将 (2) 的下界视作整数点下界。

## 7. 初版全假和同步修复

主审指出，初版 (5) 的 $u\equiv1\bmod D^2$ 使得每个调整后的试验都不是真平方。确实，由模 12 素数定理，$\mathcal P$ 中有 $\gg P/\log P$ 个 $r\equiv11\bmod12$。单个 $a$ 只用了 $k_0=o(P/\log P)$ 个底层素数，且 $p_*\notin\mathcal P$。故对每个 $d=aQ^j$，可取这样的 $r\nmid d$。因 $D^2\mid n^3+2$，有
$$
 \Delta_{u d^2}\equiv-d^2\bmod r .
$$
这在 $r\equiv3\bmod4$ 时为非平方。因此初版的 (1)–(2) 是可用于辨别方法边界的全假例子。结论仅针对初版的试验组，不涉及同一 $n$ 的其他因子对。

同步修复时令 $m_*=M D^6$，把 (5) 外加的两条级数改为
$$
 n^3+2\equiv0\bmod D^6,\qquad
 u\equiv-1\bmod D^6.
$$
模 $M$ 仍分别为 $n\equiv0,\ u\equiv a_0^{-2}$。原证明只依赖 $m_*=X^{o(1)}$、$(u,m_*)=1$ 及 $D^2\mid n^3+2$，故原估计全部保留。现在
$$
 \Delta_{u d^2}=d^2\left(\frac{n^3+2}{u d^4}-u\right).
$$
对全部 $d\mid D$，括号为整数，且模 $D^2$ 为 1。因为 $D$ 是奇数，这给出所有 $r\mid D$ 处的 $\mathbf Z_r$ 平方根，包括 $r\mid d$ 的情况。此修复消除了已知的强制素位障碍，仍未给出真平方。
