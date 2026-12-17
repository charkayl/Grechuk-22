# 分子权投影的素数与张量 Gram 公式

设 $F=x^3+y^2z+z^2$，目标 $F=2$。沿用 [X.67](../../phase_10_continuation/proofs/First_Harmonic.md) 的完全和 $G(q,h)$。本页给出可独立使用的局部引理。投影仅改变各既约分子的系数。其用途是在保留零频的同时，精确消掉指定短段里的非零 $y$ 对偶频率。本文没有证明变权后的积分是原整数点计数的下界。

## 1. 归一化

取 $p>3,\ p\equiv1\bmod3$。令 $e_p(t)=\exp(2\pi it/p)$，$\phi,\chi$ 分别为二次和三次乘法特征，均延拓为在 0 处取值 0。令 $C_j(u)=\sum_xe_p(ux^j)$，以及
$$
 S_h(u)=\sum_{y\bmod p}e_p(hy-uy^4),\qquad D(u)=p^{-1}C_2(u)C_3(4u),
 \qquad A_h(u)=p^{-1}D(u)e_p(-8u)S_h(u),\quad u\ne0.            \tag{G1}
$$
原分子为 $4u$，因为 $4(F-2)=4x^3+(2z+y^2)^2-y^4-8$。于是 $G(p,h)=\sum_{u\ne0}A_h(u)$，不带平均因子。所有公式都允许把 $h,k$ 同时乘一个模 p 的单位。还可将 $u$ 同时替换为另一个单位倍数。此处
$$
 A_{-h}(u)=A_h(u),\qquad A_h(-u)=\overline{A_h(u)},\qquad
 |A_h(u)|\le6p^{-1/2},\qquad |G(p,h)|\le8.
$$
大小界由二、三次 Gauss 和、四次加性和 Weil 界及 X.67 给出，最后一个界在 $h=0$ 时用 X.64。若 $p\equiv2\bmod3$ 且 $p>3$，则 $C_3(4u)=0$，所有行本身为零，无需投影。

记 $\tau(\xi)=\sum_x\xi(x)e_p(x)$。令
$\epsilon_p=\tau(\phi)/\sqrt p,\ c=\bar\chi(4)\tau(\chi)/\sqrt p$。
由于 $\chi(-1)=1$，两条三次 Gauss 和互为共轭，故
$$
 D(u)=\epsilon_p\phi(u)(c\bar\chi(u)+\bar c\chi(u)),\quad
 |D(u)|^2=2+c^2\chi(u)+\bar c^{\,2}\bar\chi(u),\quad
 D(u)^2=\phi(-1)|D(u)|^2.                                      \tag{G2}
$$
这里 $|c|=|\epsilon_p|=1$。最后的符号在 $p\equiv7\bmod12$ 时为负。

## 2. Hermitian 内积的主项和误差

令 $g=\gcd(4,p-1)$，$m(h,k)=\#\{\zeta:\zeta^4=1,\ h=\zeta k\}$。记
$$
 \mathcal H_p(h,k)=\sum_{u\ne0} A_h(u)\overline{A_k(u)},\qquad
 \mathcal B_p(h,k)=\sum_{u\ne0} A_h(u)A_k(u).
$$
两个量均为实数，由 $u\mapsto-u$ 得出。对所有 $h,k\bmod p$，
$$
 \mathcal H_p(h,k)=2m(h,k)-2\mathbf1_{h=k=0}
               -2(g-1)/p+E_p(h,k),\quad
 |E_p(h,k)|\le 8p^{-1/2}+2/p,\qquad E_p(0,0)=0.                 \tag{G3}
$$

**常量项。** (G2) 中的 2 给出
$$
 \frac2p\sum_{y^4=z^4}e_p(hy-kz)-2\mathbf1_{h=k=0}.
$$
第二项来自减去人为补入的 $u=0$。取 $y\ne0,z=\zeta y$，原点只算一次，所得和为 $p\,m(h,k)-(g-1)$。

**两个三次特征项。** 分别以 $\nu=\chi,\bar\chi$ 表示。求 u 和后，除模长为 1 的常数及 $p^{-3/2}$ 外，各项等于
$$
 \sum_{y,z}\bar\nu(y^4-z^4)e_p(hy-kz).
$$
这里用了 $\nu(-1)=1$。当 $y=0$ 时贡献绝对值不超过 $\sqrt p$，若 $k=0$ 则为零。对 $y\ne0$ 令 $z=ty$，因 $\bar\nu(y^4)=\bar\nu(y)$，内层 Gauss 和后得到
$$
 \tau(\bar\nu)\sum_{t\bmod p}
     \bar\nu\big((1-t^4)(h-kt)^2\big).
$$
若 $h=k=0$ 则为零。其余情况至多五个不同几何根，并且四个四次单位根中至少三个是单根，所以多项式不是立方。普通一元乘法特征 Weil 界给出 $4\sqrt p$。因此每个三次特征项至多 $4/\sqrt p+1/p$，两项之和即 (G3)。这里无需把 $h=\zeta k\ne0$ 的重合根另行补偿，因为使用了取零值的多项式表达。

特别地
$$
 \begin{aligned}
 \mathcal H_p(0,0)&=2(g-1)(1-1/p),\\
 |\mathcal H_p(h,h)-2|&\le 8p^{-1/2}+8/p\quad(h\ne0),\\
 |\mathcal H_p(h,k)|&\le8p^{-1/2}+8/p\quad(h^4\ne k^4).
 \end{aligned}                                                    \tag{G4}
$$
故零频对角在 $p\equiv1\bmod4$ 时是 $6(1-1/p)$，在 $p\equiv3\bmod4$ 时是 $2(1-1/p)$。若 $h^4=k^4\ne0$，两行相等，应按对角处理。若只有一个频率为零，用第三行。以上不涉及 Airy 层。

## 3. 非共轭项及实权

对所有 $h,k$ 有
$$
                  |\mathcal B_p(h,k)|\le192/\sqrt p .              \tag{G5}
$$
证明时用 (G2)。对 $\nu=1,\chi,\bar\chi$，分别处理
$$
 p^{-2}\sum_{u\ne0}\nu(u)e_p(-16u)S_h(u)S_k(u).
$$
将 $\mathbb F_p^\times$ 分为 $g$ 个四次幂陪集。每个取代表元 $d$，令 $u=dt^4,\ t\ne0$，计重 $g$ 次。变量替换 $x=ty$ 给
$$
 S_h(dt^4)=\sum_x e_p(-dx^4+(h/t)x).
$$

所用外部事实可直接查 [Haessig–Rojas-León，§2 开头，第 3 页](https://arxiv.org/pdf/1008.0408#page=3)，另有[作者主页原稿](https://personal.us.es/arojas/files/airy.pdf#page=3)。对于次数 $D$ 与 p 互素的多项式 f，迹为 $-\sum_x e_p(f(x)+vx)$ 的 Airy 层在整个仿射 v 直线上 lisse，秩 $D-1$，点态纯权 1，无穷处单斜率 $D/(D-1)$。这里 $f=-dx^4,\ p>3$，故秩 3、斜率 $4/3$。无需该文后续对称幂或大单值群定理。

沿 $v=h/t,k/t$ 拉回两层并张量，再乘 $\nu(dt^4)$ 的 Kummer 层和 $e_p(-16dt^4)$ 的 Artin–Schreier 层。若任一频率为 0，对应拉回为取 v=0 处纤维的常值层。所得层在 $\mathbb G_m$ 上秩 9、纯权 2。在 $t=0$ 两个 Airy 因子的斜率最多为 $4/3$，故张量斜率亦至多 $4/3$，Swan 至多 12。在 $t=\infty$ 两个 Airy 因子都 lisse，Kummer 因子驯，唯一野部分是次数 4 的加性因子。这里 $16d\ne0$，故其斜率为 4，Swan 总计 36，且没有几何余不变量。

由紧支迹公式，$H_c^0=H_c^2=0$。Grothendieck–Ogg–Shafarevich 公式给 $\dim H_c^1\le12+36=48$，Deligne 权界给每个 t 和绝对值至多 $48p^{3/2}$。这些工具与 [Fourier 层矩的论证](FourierMoments.md) 相同。将 g 个陪集合并时恰除以 g，再乘 $p^{-2}$ 和 (G2) 系数绝对值之和 4，即得 (G5)。

记实部 Gram 为 $\mathcal R_p(h,k)=\sum_{u\ne0}\Re A_h(u)\Re A_k(u)$。由对称性
$$
 \mathcal R_p=(\mathcal H_p+\mathcal B_p)/2.
$$
所以
$$
 \begin{aligned}
 |\mathcal R_p(0,0)-(g-1)(1-1/p)|&\le96/\sqrt p,\\
 |\mathcal R_p(h,h)-1|&\le100/\sqrt p+4/p\qquad(h\ne0),\\
 |\mathcal R_p(h,k)|&\le100/\sqrt p+4/p\qquad(h^4\ne k^4).
 \end{aligned}
$$
至此保留 $e_p(-8u)$ 的必要性很明确，它在非共轭内积中提供了 $e_p(-16u)$，避免了无穷处出现常值商。若更改整数目标须重新核验。

## 4. 平方自由张量及坏模数平均

设 $b>1$ 平方自由，所有 $p\mid b$ 均 $p>10^6,\ p\equiv1\bmod3$。取任意单位 $\lambda_p$，按中国剩余定理将单位分子坐标记为 $\mathbf u=(u_p)_{p\mid b}$，定义
$$
 A_{b,h}(\mathbf u)=\prod_{p\mid b} A_{\lambda_p h}(u_p),\quad
 V_{b,h}=\Re A_{b,h}.
$$
这里的 $\lambda_p$ 可以随模数的其余因子变化，唯一要求是同一 p 处所有行使用相同的单位。各素数处的分子变量已经吸收 CRT 的单位倍数及 $4^{-1}$。于是
$$
 \mathcal H_b=\prod_{p\mid b}\mathcal H_p,\qquad
 \mathcal B_b=\prod_{p\mid b}\mathcal B_p,\qquad
 \mathcal R_b(h,k)=\sum_{\mathbf u}V_{b,h}(\mathbf u)V_{b,k}(\mathbf u)
       =(\mathcal H_b(h,k)+\mathcal B_b(h,k))/2 .                 \tag{G6}
$$
右端的乘积按条目取，素数处频率按 $\lambda_p$ 缩放。先取全张量再取实部，$\mathcal R_b$ 一般不等于逐素 $\mathcal R_p$ 的乘积。

由 (G4)、(G5) 可取 $1.9\le\mathcal H_p(h,h)\le7,\ |\mathcal B_p(h,k)|\le0.2$。从而对所有 h 有
$$
 \mathcal R_b(h,h)\ge (1.9^{\omega(b)}-0.2^{\omega(b)})/2\ge0.85 .
$$
而对 $0\le h,k\le J,\ h\ne k,\ \Delta=h^4-k^4\ne0$，
$$
 \max(|\mathcal H_b(h,k)|,|\mathcal R_b(h,k)|)
 \le 192^{\omega(b)}
       \left(\frac{(b,\Delta)}b\right)^{1/2}.                       \tag{G7}
$$
在 $p\mid\Delta$ 时使用两局部行相同和对角上界即可。若除以两行范数的乘积归一化，右边至多多出因子 $1/0.85$。点值及行和也有
$$
 |A_{b,h}(\mathbf u)|\le6^{\omega(b)}b^{-1/2},\qquad
 \left|\sum_{\mathbf u} A_{b,h}(\mathbf u)\right|\le8^{\omega(b)}.   \tag{G8}
$$

记 $E_b$ 为任一上述 Gram 去掉对角后的矩阵。对 $J\le Q^C,\ X\le Q$，有
$$
 \sum_{X<b\le2X}\sup_{\lambda_p}\|E_b\|_{\mathrm{Frob}}^2
       \ll_{\varepsilon,C} Q^\varepsilon J^2
$$
其中仅取所述 b。确实，对于非零 $\Delta$，
$$
 \sum_{X<b\le2X}\frac{(b,\Delta)}{b}
 \le\frac1X\sum_{\substack{d\mid\Delta\\d\le2X}}
        d\lfloor 2X/d\rfloor \le2\,\mathrm{div}(|\Delta|).
$$
右侧 $\mathrm{div}$ 为正因子数。将 (G7) 平方，使用 $192^{2\omega(b)}\ll_\varepsilon b^\varepsilon$ 和除数函数界即可。故除 $O_{\varepsilon,C}(Q^\varepsilon J^2)$ 个 b 外，两 Gram 非对角部分的算子范数同时不超过 $1/4$，这在全部 $b\le Q$ 上也成立，二进求和只损失一个对数。对这样的 b，两矩阵最小特征值至少 $0.60$。

## 5. 实权与 Hermitian 复权两种投影

对上一节的好 b 取含零行的矩阵，令
$$
 v_0=0,\qquad v_h=-\sum_{\mathbf u} A_{b,h}(\mathbf u)
      \quad (1\le h\le J).
$$
该向量是实的。取 $c=\mathcal R_b^{-1}v$ 并定义
$$
 w(\mathbf u)=1+\sum_{j=0}^J c_j V_{b,j}(\mathbf u).
$$
这是实偶权，且
$$
 \sum_{\mathbf u} w(\mathbf u) A_{b,h}(\mathbf u)=
 \begin{cases}
  \sum_{\mathbf u}A_{b,0}(\mathbf u),&h=0,\\
   0,&0<|h|\le J .
 \end{cases}                                                       \tag{G9}
$$
因为实偶性使虚部总和自动为零。(G8) 和最小特征值给
$$
 \|w-1\|_\infty\le 2(J+1)48^{\omega(b)}b^{-1/2}.
$$
故 $J\ge1,\ b>J^2 Q^\eta$ 时，右侧 $\ll_\eta Q^{-\eta/3}$，权在充分大 Q 时为正。对全部整数 h，包括 $|h|>J$，还可由 (G8) 及点值界得到
$$
 \left|\sum_{\mathbf u} w(\mathbf u) A_{b,h}(\mathbf u)\right|
 \le 8^{\omega(b)}+2(J+1)288^{\omega(b)} .
$$
这可配合实积分的快速衰减处理频率截断后的余项。

若只要求 $w(-\mathbf u)=\overline{w(\mathbf u)}$，可改取 $c=\mathcal H_b^{-1}v$ 及
$w=1+\sum_j c_j\overline{A_{b,j}}$。
$\mathcal H_b$ 为实对称矩阵，故 c 实，直接从 Hermitian 内积得到同一 (G9) 和权偏差界。此方案只用 (G3)、(G4)，可略去整个 Airy 步骤。无论哪种权，(G9) 控制的是目标振荡积分中的特定行。对所有非零整水平的傅里叶系数都非正，是额外要求，不能由 (G9) 推出。
