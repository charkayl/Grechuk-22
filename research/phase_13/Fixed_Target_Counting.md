# 固定水平 8 的解析问题

## 基本对象

令 $F=x^3+z^2+y^2z,\ w=2z+y^2$。则 $4(F-2)=w^2+4x^3-y^4-8$。所有整数 w 解由模 4 自带正确奇偶性。$w=0$ 迫 $y=2v,\ x^3=4v^4+2$，模 4 不可能。故按闭盒带符号 $(x,y)$ 计的 $N(T)$ 正好是同盒所有整数三元组的一半。另对 y 取绝对值时必须单独处理零。

定义一类固定光滑权 $W\ge0$，紧支于 $X<0,Y>0,Z>0$，在 $(-1,1,(\sqrt5-1)/2)$ 附近正。记 $e(u)=\exp(2\pi iu)$，
$$
 S_T(\alpha)=\sum_{\mathbb Z^3} W(x/T^4,y/T^3,z/T^6)e(\alpha(F-2)),\qquad
 \mathcal N_W(T)=\int_0^1 S_T(\alpha)d\alpha.
$$
正交性说明积分只计固定目标的真解。该权选取的是一片非退化区域，$\mathcal N_W(T)\le 2\|W\|_\infty N(C_W T)$。沿无界尺度有正的加权命中已足以证明无穷，因为支集离原点有正距离。实密度 $\mathfrak J(W)=\int_{F=0}W\,dS/|\nabla F|>0$，不同于完整盒 J。完整盒的候选系数及严格截尾见 [XIII.7](Singular_Series.md)。

## XIII.5　完整主弧与其余部分

取 $\mathfrak M(Q)=\bigcup_{q\le Q,(a,q)=1}\{|\alpha-a/q|\le Q/(qT^{12})\}$ 在圆周上每个分数只取一次，以下 $Q<T^4$ 时各弧不交。记 $Y=T^3$，
$$
 G(q,h)=q^{-2}\sum_{a\bmod q}^*\sum_{\boldsymbol r\bmod q}
 e((a(F(\boldsymbol r)-2)+h r_y)/q).
$$
由 [X.66](../phase_10_continuation/proofs/Major_Arcs.md) 与 [X.68](../phase_10_continuation/proofs/Extended_Arcs.md)，对 $T^3\le Q\le T^{4-\eta}$、任意固定 $\eta>0$，有
$$
 \int_{\mathfrak M(Q)}S_T=T\mathfrak S\mathfrak J(W)
 +T\sum_{q\le Q}\frac1q\sum_{h\ne0}G(q,h)\Phi_T(q/Q,hY/q)
 +O_{W,\eta}(TQ^{-1/6}).
$$
$\Phi_T$ 见 [XIII.6](Minor_Arc_Analysis.md)。理由是 $\alpha=a/q+t/T^{12}$ 分块使 Poisson 体积因子为 $T^{13-12}$。x 或 z 的非零对偶频有 $Q/T^4$ 节省，可积分任意次。零频采用 [X.65](../phase_10_continuation/proofs/Singular_Series.md) 有序尾界。所有既约分子使用相同积分区间。

对 $Q=T^3(\log T)^\tau,\ 0\le\tau<\kappa$，整弧有符号积分为
$$
 T\mathfrak S\mathfrak J(W)+O_{W,\tau,\epsilon}
 (T(\log T)^{-\kappa+\tau+\epsilon}),\qquad
 \kappa=1-\frac2\pi\int_{\mathrm U(4)}|\mathrm{Tr}\,U|\,dU\in(0.43619,0.43702).
$$
证明分两步。[Fourier 层与模数分解](agent_analytic/FourierMoments.md) 给不依赖行列式相位的 $\kappa_*=0.43041777\ldots$。[行列式和素理想角平均](agent_analytic/DeterminantLimit.md) 将其换成上式的 $\kappa$。关键的新输入是 $y^4+8$ 六次特征 Fourier 层的三阶伪反射、几何 $\mathrm{SL}_4$ 及行列式三次幂的显式值。该值使不平衡矩在分裂素数倒数加权下消失。误差只用固定矩与先定精度的多项式逼近。

**未控制的量。** 记 $\mathcal R_W$ 为补弧积分。若对某个这样的 W 和 $\tau$ 有
$$
 \limsup_{T\to\infty}\mathcal R_W(T)/T>-\mathfrak S\mathfrak J(W),
$$
则沿子序列 $N(C_WT)\gg T$，由 [VI.7 复核及非稠密推论](agent_geo/VI7_Audit.md) 得 Zariski 稠密。该不等式尚无证明，只是单侧门槛。取共轭对称的弧，故所写积分为实数。现有弧总长度 $O(Q^2/T^{12})$，余弧长度趋于 1。

## XIII.8　非零频的有符号部分

对 $Q=T^{3+\delta},\ 0<\delta<1,\ H=Q/Y$，[XIII.6](Minor_Arc_Analysis.md) 证明 $Q/2<q\le Q$ 的逐频绝对质量恰为 $TH(\log Q)^{-\kappa+o(1)}$。[公因子分层](agent_analytic/CommonDivisor.md) 则给全部 $q\le Q$ 中 $(q,h)\ge H^{1-\sigma}$ 的**有符号**部分
$$
 O_\epsilon(TQ^\epsilon H^{(4\sigma-1)/3}),\qquad 0<\sigma<1/4,
$$
而同一子和绝对质量至少为常数乘 $TH^\sigma/(\log Q)^2$。光滑更换公因子截断和弧宽后，指数可用 $(3\sigma-1)/2$，限 $\sigma<1/3$。这是固定目标的实质抵消。关键是约分 $h/q=k/r$，将 $n\mid(q,h)$ 且 $(n,6r)=1$ 部分从 CRT 中提出，此时积分第二个变量与 n 无关。方法仍留下 $h,q$ 互素和其他小公因子情形，也未控制整个余弧。

## 历史接口

[XII.1](../phase_12/proofs/False_Hits.md) 的 $M/\Delta\le T^{2/3-\eta}$ 结论是离根有正偏移的窗口。模数根数二阶矩、周期 Fourier 展开、二阶导数和 Erdős–Turán 的 $H=T^{2/3}$ 选择给 $T^{19/3+\epsilon}$ 误差。每次命中都满足 $\Delta\le w-\sqrt D<2\Delta$，因此排除平方。[窗口复核](agent_analytic/WindowReview.md) 另列改进。无论窗口如何优化，此处的正主项都不能移植到固定整数水平。

## 进一步结果及适用范围

XIII.8 显示的硬截断指数已使用 [临界线均方改进](agent_analytic/HardTail.md)。它先用次数 2 与 4 的两条 Hecke 函数方程分别取二阶矩，再以 Cauchy 控临界线积。由 $X^{1/2}V^{1/2}$ 与 $X/V$ 平衡得自然部分和 $O_\epsilon(X^{2/3+\epsilon})$。未用临界线平方根抵消假设。

[单频实权](Reweighted_Arcs.md) 与 [双频变权](Dual_Arcs.md) 把正积分推至 $Q=T^{4+\delta}$ 的一段，但变权不可无代价地撤掉。按 [实际假水平检验](agent_geo/Reweighted_Review.md)，在单频范围内真解仅贡献 $o(1)$，假水平独自给整个主项。参见 [乘子符号测试](Multiplier_Test.md)。这些结论没有解决补弧抵消。

## XIII.14　互素项也有跨分母抵消

对固定 $0<\delta<1,\ Q=T^{3+\delta},\ H=Q/T^3$，[互素子族](agent_analytic/Coprime.md) 在 $Q/2<q\le Q$ 提供一批事先选定的平方自由分母。就在 XIII.5 的原始有符号积分中，对全部 $(q,h)=1,\ h\ne0$ 的 y 对偶项，先合并其中一个中等素因子 m 的选择，再对其余指标取绝对值。有一常数 $c=c(\delta)>0$ 和这样的子族，使上述合并后的总量 $\ll T Q^{-c/2}$，而不合并的绝对质量 $\ge TQ^{c/2}(\log Q)^{-\kappa+o(1)}$。无额外变权。未选稀疏子族时，该类分母的绝对质量保留整段的对数指数，有符号估计给固定幂次节省，尚不足以压至 $o(T)$。证明利用不同 m 所给缩放比的四次方不为 1，使局部无穷处的野惯性特征不能通过扭曲配对。

## 在真正的平方根相位上计数

[双层筛](Coupled_Sieve.md) 加 [混合进制分组](Simultaneous_Transfer.md) 可使 $X^{1-o(1)}$ 个 n 都有实际平方根相位的低频抵消及缩窗下界。精度为 $e^{-(\log X)^\nu}$，任意 $0<\nu<1/2$。此处 $X$ 是 $-x$ 的规模，不能代作自然高度 T。每个候选对都在规定的素位有根，选定的近整数却只自动满足较弱的同余。

## 固定常数 2 的因子三元组

[强全根短矩形](agent_analytic/Strong_Weyl.md) 与 [完整三元组分布](Full_Triple_Distribution.md) 用同一稀疏支集二阶矩，但后者还保留 $v=(n^3+2)/u$ 的模类。特别是 $2\bmod3$ 的素数组成的无平方因子模数上，差值在主项中严格均匀。真平方筛只产生上界。
