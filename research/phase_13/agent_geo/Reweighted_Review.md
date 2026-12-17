# 分子变权主弧的独立复核

对固定 $0<\delta<1$，XIII.9 的实正权与 Hermitian 复权均成立。平方满部分使用 $M(p^2)\le4$ 后，坏模数的总误差在整个所述区间节省幂次。以下同时给出一条直接针对实际假水平的撤权障碍。[主稿](../Reweighted_Arcs.md) [素数与张量 Gram](../agent_analytic/Gram.md)

## 素数层

对 $p>3,\ p\equiv1\bmod3$，把原分子写为 $4u$，用 $2z+y^2$ 换元。置 $S_h(u)=\sum_y e_p(hy-uy^4)$、$D=p^{-1}C_2(u)C_3(4u)$，则 $A_h(u)=p^{-1}D(u)e_p(-8u)S_h(u)$。因立方和实、二次 Gauss 和平方为 $p\phi(-1)$，有

$$
 |D|^2=2+c^2\chi(u)+\bar c^2\bar\chi(u),\quad
 D^2=\phi(-1)|D|^2,\qquad |c|=1.
$$

$S_{-h}=S_h$ 由 $y\mapsto-y$，进而 $A_h(-u)=\overline{A_h(u)}$。这两个等式作用不同。前者允许短频率仅索引 $0,\dots,K$，后者保证 Gram 及各列之和为实数。$p\equiv2\bmod3$ 时，单位分子下的立方和本身为零，包括 $h=0$。

令 $\mathcal H=\sum_u A_h\overline{A_k}$、$\mathcal B=\sum_u A_hA_k$，$g=\#\mu_4(\mathbf F_p)$，$m(h,k)=\#\{\zeta:\zeta^4=1,\ h=\zeta k\}$。$\mathcal H$ 中相位 $e_p(-8u)$ 抵消。将常数角色项先对 $u\ne0$ 求和，贡献恰为

$$
 2m(h,k)-2\mathbf1_{\{h=k=0\}}-2(g-1)/p.
$$

末项来自曲线 $y^4=z^4$ 的原点只计一次。三次特征项在对 $u$ 求和后得到 $p^{-3/2}$ 乘二维特征和，另乘模长 1 的常数。$y=0$ 段贡献至多 $p^{-1}$。在 $y\ne0$ 取 $z=ty$，对 $y$ 求 Gauss 和，剩下一元三次特征，多项式形如 $(1-t^4)(h-kt)^2$。若 $(h,k)\ne(0,0)$，四次单位根中至少三个为单根，故可用 Weil 界 $4\sqrt p$。两非平凡项合计至多 $8p^{-1/2}+2p^{-1}$；在 $(0,0)$ 恰为零。因此零频对角为 $2(g-1)(1-1/p)$，非零频对角为 $2+O(p^{-1/2})$，$h^4\ne k^4\bmod p$ 时为 $O(p^{-1/2})$。$h^4=k^4\ne0$ 的同余情形确实给重复列，因为可用 $y\mapsto\zeta y$。

$\mathcal B$ 中仍有 $e_p(-16u)$。在每个四次幂陪集 $u=dt^4$ 上，这给两个四次 Airy 层在 $h/t,k/t$ 处的迹之积，乘驯 Kummer 层和 $-16dt^4$ 的加性层。四次 Airy 层在有限处光滑，秩 3、纯权 1、无穷处斜率 $4/3$。零频对应常值拉回。于是张量秩 9，纯权 2，在 $t=0$ 的 Swan 至多 12，在 $t=\infty$ 的 Swan 为 36。后者每个斜率均为 4，所以没有几何余不变量。由 $\chi_c(\mathbb G_m)=0$，紧支一阶上同调维数至多 48，迹界为 $48p^{3/2}$。每个陪集的 $t$ 覆盖有 $g$ 重，合并正好抵消陪集数；归一化乘 $p^{-2}$，$|D|^2$ 展开的系数绝对值之和为 4。得到 $|\mathcal B|\le192p^{-1/2}$，包括两个频率都为零。Airy 只用于实权；复权可直接用 $\mathcal H$。[Airy 局部性质](https://arxiv.org/pdf/1008.0408#page=3)

对 $p=7,13,19,31,37,61,73,97$ 逐 $h,k\bmod p$ 直接复算三角和，核对了零频精确对角、Hermitian 主项余项和非共轭界。对 $q=91$ 以六组频率、全部单位分子另核对了 CRT。数值只作小样本校验。

## CRT、例外与逆矩阵

若 $q=mb$，原分子和频率在 $b$ 分量分别为 $a\bar m,h\bar m$，在 $m$ 分量分别为 $a\bar b,h\bar b$。完全和乘法没有额外常数，因为 $q^{-2}=m^{-2}b^{-2}$。内积分子逐 CRT 坐标求和，$\mathcal H_b=\prod_{p\mid b}\mathcal H_p$，$\mathcal B_b=\prod_{p\mid b}\mathcal B_p$，每个局部频率另有单位扭转。实部 Gram 恰为 $(\mathcal H_b+\mathcal B_b)/2$，它无需把逐素数实部 Gram 相乘。取充分大的固定 $p_0$ 后，可用 $\mathcal H_p(h,h)\ge1.9$ 和 $|\mathcal B_p|\le0.2$，使实部对角统一至少 $0.85$；$b=1$ 单列到坏类。

索引限在 $0\le h,k\le K$，$h\ne k$ 时整数 $n=h^4-k^4\ne0$。归一化后非对角元绝对值的平方 $\ll_\epsilon b^\epsilon (b,n)/b$，其中所有 $m$ 共用同一个上界。对 $B\le b<2B$，其因子 $(b,n)/b$ 求和不超过 $2\tau(|n|)$。所以除至多 $O_\epsilon(K^2T^\epsilon)$ 个 $b$ 外，非对角部分的 Frobenius 范数至多 $1/2$。归一化 Gram 的特征值都在 $[1/2,3/2]$，逆的算子范数至多 2。再把 $b<K^2T^{2\eta}$ 归入坏类，二进区间坏数至多 $O_\epsilon(\min(B,K^2T^{2\eta+\epsilon}))$。

用归一化列解 Gram 方程，右端第零项为零，其他项为相应未加权列和的相反数。右端二范数 $O_\epsilon(\sqrt K\,T^\epsilon)$，系数向量亦然。每个分子处用 Cauchy–Schwarz 得 $\|\Delta\|_\infty\ll_\epsilon K b^{-1/2}T^\epsilon\le T^{-\eta/2}$。同一个矩阵谱上界还给 $\|\Delta\|_{2,b}\ll_\epsilon\sqrt K T^\epsilon$。实权用实部列，所得 $\Delta$ 实偶，虚部配对消去。复权用共轭列，Gram 实对称保证系数为实，权重仍有共轭对称。权仅依赖于 CRT 的 $b$ 坐标，故保留 $q$ 上零频，并精确消去 $0<|h|\le K$。即使 $m$ 分量的列和为零也无影响，因为整个证明无需除以该列和。

## $\delta<1$ 的误差

当 $p>3,\ \nu=2$，二、三次和的模长分别是 $p,p$。在既约分子高位求和后，$y^4+8=0\bmod p$，至多四个简单根；对 $y$ 的高位求和，每根至多允许一个非零分子低位。因此剩余代价至多 $4p^2$，归一化给 $M(p^2)\le4$。指数 $\nu\ge3$ 可用 $M(p^\nu)\le Cp^{\nu/6}$。在大素数 $p>p_0$ 的 Euler 因子中，指数 2 的项为 $O(p^{-1-2\epsilon})$，指数至少 3 的和为 $O(p^{-1-3\epsilon})$。有限小素数各自是几何尾，从而

$$
 \sum_{\text{允许的 }m} M(m)m^{-1/2-\epsilon}<\infty,\qquad
 \sum_{m\le X}M(m)\ll_\epsilon X^{1/2+\epsilon}.
$$

对坏 $b$，$T^{-1}$ 乘相应非零频误差至多 $Y^{-1}\sum_{q\le Q,\ b\text{坏}} M(m)b^\epsilon$。理由是积完 $t$ 的核一致关于 $hY/q$ Schwartz，且 $\sum_{h\ne0}(1+|h|Y/q)^{-A}\ll q/Y$。逐 $b$ 的二进区间求和得

$$
 \ll_\epsilon Y^{-1}T^\epsilon Q^{1/2}
 \sum_{B\ {\rm dyadic}}\min(B,K^2T^{2\eta})B^{-1/2}
 \ll_\epsilon T^{-3(1-\delta)/2+2\eta+\epsilon}.
$$

在 $K=\lceil T^{\delta+\eta}\rceil,\ \eta=(1-\delta)/10$ 时节省幂次。好 $b$ 的 $|h|>K$ 有 $|h|Y/q\ge T^\eta$，高阶衰减压过平凡完全和及全部分母计数。对 $x,z$ 至少一个非零的频率，最大缩放频率 $U\ge T^4/q$，而弧内 $|t|\le Q/q$。沿取得最大频率的坐标分部积分，给任意次 $U^{-1}$；因 $U\ge T^4/Q$ 且 $U\ge (T^3/Q)\|\mathbf h\|_\infty$，可同时获得任意幂次节省与频率可和性。有界分子权不影响这些估计。零频保持原样，适用既有零频尾。由此核对了整个 $\delta<1$ 的总误差。

## 真实可达假水平承担变权主项

令 $m_T$ 为拼接弧权，$c_T(n)=\int m_T(\alpha)e(n\alpha)d\alpha$，并令 $N_{W,n}$ 为 $F=2+n$ 的三元组 $W$ 权重总和。由共轭对称，$c_T(n)$ 为实数。在 $W$ 支集覆盖的所有水平 $|n|\ll_W T^{12}$ 上，

$$
 N_{W,n}\ll_{W,\epsilon}T^{4+\epsilon}.
$$

固定 $x$ 后令 $u=-z,\ v=y^2+z$，则 $uv=x^3-(2+n)$。右端非零时，除子对和 $y$ 的两个符号给 $O(\tau(|x^3-2-n|))$ 个原像。右端为零的 $x$ 至多一个，且 $z=0$ 或 $z=-y^2$；即使放宽支集，也只有 $O_W(T^3)$ 个候选。按弧长度估计 $\sup_n|c_T(n)|\ll Q^2/T^{12}$，故**真解的原始贡献** $c_T(0)N_{W,0}=O_\epsilon(T^{-2+2\delta+\epsilon})=o(1)$。变权主项于是满足

$$
 \sum_{n\ne0}c_T(n)N_{W,n}
 =T\mathfrak S\mathfrak J(W)+O(T^{1-c_\delta}).
$$

对所选非负 $W$，正贡献已经出现在实际达到的非零整数差上。第一重界 $\sup_n|c_T(n)|\ll Q^2/T^{12}$ 给至少 $\gg T^{7-2\delta}$ 个带正系数的假三元组，以及 $\gg_\epsilon T^{3-2\delta-\epsilon}$ 个不同假水平。

本构造还可提高该下界。对未加权的弧，$n\ne0$ 时用 Ramanujan 和恒等式 $\sum_{d\mid(q,n)}d\mu(q/d)$，取绝对值并按 $d$ 先求和，得 $|c_{\rm un}(n)|\ll Q T^{-12}\tau(|n|)(1+\log Q)$。对校正项，每个好 $q=mb$ 的分子权改变量总和至多 $\varphi(m)\sqrt{\varphi(b)}\|\Delta\|_{2,b}$。配以该弧半宽与 $\sum_m m^{-1/2-\epsilon}<\infty$，得到

$$
 |c_T(n)-c_{\rm un}(n)|
 \ll_\epsilon \frac{Q\sqrt K\,T^\epsilon}{T^{12}}\sum_{mb\le Q}b^{-1/2}
 \ll_\epsilon \frac{Q^{3/2}\sqrt K\,T^\epsilon}{T^{12}}.
$$

因此固定构造有 $\gg_\epsilon T^{17/2-2\delta-\eta/2-\epsilon}$ 个带正系数的假三元组，且水平至少 $\gg_\epsilon T^{9/2-2\delta-\eta/2-\epsilon}$ 个。可按所需 $\epsilon$ 重新选一个更小的正 $\eta$，仍保有变权主项。此处的假三元组计数用固定 $\|W\|_\infty$ 从加权计数推出。

撤权的差在每个好模数的短非零频上，恰好恢复原来的有符号频率项。Gram 法控制了校正成本和例外模数，却没有给回原项的有符号抵消。上述计算给出乘子符号条件在实际支集上的定量失败，未给出未加权积分误差的下界。
