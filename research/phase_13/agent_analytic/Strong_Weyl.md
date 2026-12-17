# 三维乘子下的全模二维 Weyl 和及短矩形

本页把 [基础全根证明](Cubic_Weyl.md) §9 的幂次提升到足以在原问题所用的短区间上给渐近。原模数始终遍历全部正整数。三个输入为该文 §§2、5、9、10 的理想及代数恒等式、[三维中心化方差](Gamma_Three.md) 及下文 §4 所列的带周期权短和估计。

## 1. 结论

$2\le U<V\le2U,\ \mathbf x_{u,n}=(n/u,n^2/u)\bmod1$。求和符号 $\sum_*$ 表示所有 $U<u\le V$ 的全部根 $n\bmod u,\ n^3+2\equiv0\bmod u$。则

$$
 \sup_{\substack{\mathbf h\in\mathbf Z^2\\
              0<\|\mathbf h\|_\infty\le U^{.1}}}
 \left|\sum_* e(\mathbf h\cdot\mathbf x_{u,n})\right|
     \ll U^{1-.0035}.
 \tag{1}
$$

若 $I,J$ 是任意圆弧，$w=|I||J|$，则更精细地有
$$
 S=\sum_*\mathbf1_{I\times J}(\mathbf x_{u,n})
 =c_K(V-U) w+
 O_\epsilon\!\left(U^{1-161/24000+\epsilon}
                     +U^{1-.0035}\sqrt w\right).
 \tag{2}
$$
这里 $161/24000=.00670833\ldots$，$c_K>0$ 如基础证明 (10)。特别地当 $V-U\asymp U,\ w\ge U^{-2/321}$，误差为 $O(U^{-.0003}(V-U) w)$。若只关心 $n/u$，可令第二弧为全圆。式 (2) 从一个更准确的加权计数恢复，无须假定未加权的根早已在短区间均匀分布。

## 2. 权重与稀疏支集

沿用 $A=U^{1/3}$ 及基础证明 (2) 的归一化区域 $\mathcal R$。本原点 $\alpha\in\mathcal R$ 与全部根逐一对应。由 [Gamma_Three.md](Gamma_Three.md) 取
$H=A^{.007},\ \Gamma,\ G=\#\Gamma\asymp H^3,\ \mu,\ Z_\gamma$，并设
$$
 \omega(\alpha)=\frac1{\mu G}\sum_{\gamma\in\Gamma}Z_\gamma(\alpha).
$$
这个权非负且 $O(1)$。由三维方差，
$$
 \sum_{\alpha\in\mathcal R}|\omega(\alpha)-1|^2
   \ll A^3/G\ll U^{1-.007}.
$$
因此对任一只支于 $S_0$ 个根、模至多 1 的振幅 $f$，Cauchy 给出
$$
 \left|\sum_* f-\sum_*\omega f\right|
       \ll \sqrt{S_0 U^{1-.007}} .
 \tag{3}
$$
$S_0$ 是该支集的实际计数，可以含未知的目标计数。式 (3) 是后续短矩形界的关键。

## 3. 精确处理非本原点和剥模异常

固定一个 $\gamma\in\Gamma$，记 $g=N\gamma\asymp A^{.021}$。有 $g$ 奇且无平方因子。置
$$
 \beta=\gamma\alpha=a+b\theta+c\theta^2,\quad
 q=a^3-2b^3,\quad
 Q=|q|,\quad
 q_*=\prod_{\substack{p\parallel q\\p\nmid6g}}p,\qquad q_b=Q/q_* .
$$
注意 $a,b,c$ 为 $\beta$ 的坐标。由 $Z_\gamma$ 只计 $q\ne0$。设 $B_0=C A^{1.007}$ 为三坐标的统一上界。固定 $a,b$ 后 $c$ 在模 $g$ 的唯一剩余类中，写为 $c=c_0+gj$，$j$ 所在区间的长度上界 $B=C' A^{.986}$，见三维方差 §6。该截线在 $\mathcal R$ 中至多为有界个区间。

先剔除 $Q<A^{2.8}$ 或 $q_b>A^{.21}$。对每个 $\gamma$，前一种损失
$$
 \ll B_0 A^{2.8/3} B \ll A^{2.927}.
$$
对后一种重复基础证明 §4 的计数，并明确所用参数。设
$$
 q_{\mathrm f}=\prod_{p^e\parallel q,\ e\ge2}p^e,\qquad
 l=\prod_{p^e\parallel q,\ e\ge2}p^{\lfloor e/2\rfloor}.
$$
因 $q_b\le6g q_{\mathrm f}$，有 $l\gg A^{.063}$。令 $t=\gcd(a,b)$，若 $t>A^{.021}$，直接求和给
$O(B_0^2 B A^{-.021})=O(A^{3-.021})$
个三元组。其余 $t$ 置 $l_1=l/(l,t^2)\gg A^{.021}$，则 $l_1^2\mid(a/t)^3-2(b/t)^3$。依基础证明的本原向量方向间距界，对每个 $t,l_1$ 的 $(a,b)$ 计数
$$
 \ll_\epsilon A^\epsilon\left(1+(B_0/t)^2/l_1^2\right),\qquad
 l_1\ll (B_0/t)^{3/2}.
$$
总损失
$\ll_\epsilon A^\epsilon B(B_0^{3/2}+B_0^2 A^{-.021})\ll_\epsilon A^{3-.021+\epsilon}$。
这些估计对每个 $\gamma$ 一致，后续平均不再损失乘子数目。

若 $Z_\gamma\ne0$，任选其一对 $p_1,p_2$，区间如三维方差 §1，固定 $a,b$ 后这一选择不再改变。因 $q_b\le A^{.21}$，两个素数都留在 $q_*$ 中。有
$$
 q_*=q_0 p_1p_2,\quad
 A^{1.375}\le q_0\ll A^{1.811},\quad
 p_1\le A^{.6025},\qquad p_2\le A^{.6125}.
 \tag{4}
$$

写 $\mathbf h=(h_1,h_2)\ne0,\ \|\mathbf h\|_\infty\le A^{.3}$，沿用基础证明 §§5、9 的 $E',H',T,T_2,C'=b^2-ac$，这里 $H'$ 是该文 (9) 的三次式 $4ac^2-4a^2b+4b^2c$，以免与乘子尺度 $H$ 混淆。非零频率的相位在本原点上等于
$$
 e_{q_b}(\sigma\overline{q_*}J_b)
 \ e_{q_*}\left(\sigma\overline{q_b}\,ag(h_1 b+h_2 a)\,\overline{C'}\right)
 \ e\left(\frac{h_1 E'+h_2 H'}{qu}\right),\qquad \sigma=\operatorname{sgn}(q),
 \tag{5}
$$
其中 $J_b$ 由
$$
 J_b\,\alpha^\#\equiv\gamma(-h_1T+h_2T_2)\bmod q_b\mathcal O
\tag{6}
$$
唯一确定。这里 $u=N\alpha$ 仍为原始模数。实相位可换成 1，每项误差 $O(A^{.3+3.021-2.8-3})$，全部相加不影响以下幂次。

**本原条件由相位定义域精确实现。** 对任意 $\alpha$，若 (6) 无唯一标量解，或 $(C',q_*)>1$，则将前两个相位的积置零。这样对每个非本原点都等于零。事实上若 $p\mid\mathrm{ct}(\alpha^\#)$，则 $p$ 整除 $\beta^\#=\gamma^\#\alpha^\#$ 的所有坐标，特别是 $A_0=a^2-2bc$ 和 $C'$，故
$p\mid q=aA_0-2b C'$。
若 $p\mid q_*$，已被逆元条件剔除。若 $p\mid q_b$，则 (6) 即使有解，给解加上 $q_b/p$ 仍是不同的解。由此可直接对全体 $\alpha$ 求和，无须 Möbius 反演。

沿 $c=c_0+gj$，$\alpha=(a+b\theta+c\theta^2)\gamma^\#/g$ 在 $j$ 上为整系数仿射式。故 (6) 的唯一性条件与解 $J_b$ 只依赖于 $j\bmod q_b$。第一因子连同其定义域指标是有界周期权，周期 $q_b$。第二因子的分母 $C'$ 在 $j$ 上为一次式，斜率 $-ag$ 是 $q_*$ 的单位。分子系数记为 $w_0$，则
$$
 (w_0,q_0)\le |h_1^3+2h_2^3|\le3A^{.9},
$$
理由同基础证明 §9。

## 4. 带周期权的估计及指数核算

采用 [全根审查 §7 的带周期权两次差分引理](../agent_geo/Cubic_Weyl_Review.md)。具体地，模 $q_*=q_0p_1p_2$ 无平方因子，各素因子 $>4$，分母为斜率可逆的一次式，分母非单位处取零，另乘任一个模 $q_b$ 的有界权，$(q_b,q_*)=1$。区间长度至多 $B$ 时上界为
$$
 \ll_\epsilon A^\epsilon\left(
 B q_0^{-1/8}(q_0,w_0)^{1/8}
 +B^{3/4}q_0^{1/8}
 +B^{3/4}p_1^{1/4}
 +(B p_2 q_b)^{1/2}\right).
$$
若严格按所引引理中的平方常数项书写，可先平移 $j$ 使 $c_0+gj\equiv gj'\bmod q_*$，这只平移了区间及周期权。该引理首轮按 $p_2 q_b$ 类 Cauchy 去掉全部周期权。补全时非零频的公因数由频率除数求和控制，因此第二项无须加 $(q_0,w_0)^{1/8}$。

将 (4) 和 §3 末的系数界代入，四项的指数依次至多
$$
 \begin{array}{ll}
 .986-(1.375-.9)/8=.926625, &
 3(.986)/4+1.811/8=.965875,\\
 3(.986)/4+.6025/4=.890125, &
 (.986+.6125+.21)/2=.90425.
 \end{array}
$$
因此计入 $O(A^{2.014})$ 对 $a,b$ 后，固定 $\gamma$ 的贡献为 $O_\epsilon(A^{2.979875+\epsilon})$，这里 $Z_\gamma$ 在固定 $a,b$ 后是有界常数。剔除的异常 $O_\epsilon(A^{2.979+\epsilon})$ 更小。以 $1/(\mu G)$ 对所有乘子合并，得到
$$
 \sup_{0<\|\mathbf h\|_\infty\le U^{.1}}
 \left|\sum_*\omega(\alpha)e(\mathbf h\cdot\mathbf x_{u,n})\right|
     \ll_\epsilon U^{1-161/24000+\epsilon}.
 \tag{7}
$$
这是因为 $3-2.979875=.020125=161/8000$。由基础证明的总根数 $O(U)$，在 (3) 中用 $S_0\ll U$，结合 (7) 就得 (1)。

## 5. 由加权矩形恢复实际短区间计数

记 $T=\sum_*1=c_K(V-U)+O_\epsilon(U^{2/3+\epsilon})$，$T_\omega=\sum_*\omega$。则
$$
 T_\omega=T+O(U^{1-.0035})
$$
由 (3) 立即成立。以 $S_\omega$ 表示 $I\times J$ 上的加权计数。由 (7) 得
$$
 S_\omega=w T_\omega+O_\epsilon(U^{1-161/24000+\epsilon}).
\tag{8}
$$
为直接核验，取 $\sigma=U^{-.02}$，对每个圆弧先向外扩 $\sigma$ 或向内收 $\sigma$，再与支于 $[-\sigma,\sigma]$ 的归一化非负光滑核作周期卷积。扩到全圆或收到空集时用相应常数。这给出上下夹逼的两个非负光滑函数。各自零频是弧长加 $O(\sigma)$，非零频的绝对值
$O_D(|h|^{-1}(1+\sigma|h|)^{-D})$，其中 $D>0$ 任意固定。两坐标相乘后系数绝对和 $O(\log^2 U)$，截到 $\|\mathbf h\|_\infty\le U^{.1}$ 的尾任意幂小。由于 $\omega\ge0$，上下夹逼均可用。代入 (7) 并吸收对数即证 (8)。

最后在 (3) 中只取真支集，得到
$$
 |S-c_K(V-U)w|
 \ll_\epsilon U^{1-161/24000+\epsilon}
       +wU^{1-.0035}+\sqrt{S U^{1-.007}}.
$$
先用 $\sqrt{S U^{1-.007}}$ 的常数倍至多 $S/2+O(U^{1-.007})$，解得
$S\ll_\epsilon wU+U^{1-161/24000+\epsilon}$。
将此上界代回，因为 $.007>161/24000$ 且 $0\le w\le1$，最后一项至多常数乘
$U^{1-.0035}\sqrt w+U^{1-161/24000+\epsilon}$。
这就证明了 (2)。特别地 $w\ge U^{-2/321}$ 时，相对误差的两个指数余量分别为
$161/24000-2/321=.0004778\ldots$
与 $.0035-1/321=.0003847\ldots$，足以取所述的 .0003。

## 6. 范围

式 (2) 不需要 $u$ 平方自由、可分解成指定大小的因子或满足素数条件。它对 $(n/u,n^2/u)$ 在全部模数上提供联合分布。不能直接将其限制到素数模数，也没有估计特定曲线 $(n^3+2)/u-u=y^2$ 上的真点数。常数及输入条件含 [基础证明](Cubic_Weyl.md) 所列的原始三次域事实。本稿的定量部分另依赖 [三维覆盖](Gamma_Three.md) 和 [带周期权差分](../agent_geo/Cubic_Weyl_Review.md)，不作外部优先权认定。
