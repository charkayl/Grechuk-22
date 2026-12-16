# 本阶段 任意倍数单步审稿

A4 通过。定义 $s=(-x)^3/(2-t^2)$，将纤维缩放到固定 CM 曲线 $E_0:v^2=u^3+1$。有 $u^3=s,\ v^2=1+s$，故 $[\mathbb Q(u,v):\mathbb Q]\le6$，加入复乘域 $\mathbb Q(\sqrt{-3})$ 后至多 12。固定非零周期基，把点的对数 $\lambda$ 取在远离 0 的固定平移基本平行四边形，可统一控制其模及倒数。选距 $m\lambda$ 最近的周期 $a\omega_1+b\omega_2$，格点整数坐标为 $O(|m|)$。原定理允许两条非零周期作原点的对数。对 $(m,-a,-b)$ 的一条方程，核的 Plücker 高度是 $O(\log(2|m|))$。式 (6) 中次数、辅助参数和两条周期对应的对数高度选项均固定，只有第三个点的高度增长，故 $\Lambda=m\lambda-a\omega_1-b\omega_2\ne0$ 时
$$
 \log^-|\Lambda|\le C(1+\widehat h(P))\log(2|m|).
$$
[Ably–Gaudron，原始公式 (6) 与完整定理](https://www.numdam.org/item/10.1016/j.crma.2003.09.018.pdf#page=3)

也可用 Yap Corollary 5.4，对 $\Lambda/m$ 取两个有理系数 $-a/m,-b/m$，它们的高度为 $O(\log(2|m|))$。规范第一周期为 1 只使最后结果增加固定误差。 [Yap，Corollary 5.4](https://arxiv.org/pdf/2302.01562#page=22)

唯一极点阶为六，故该估计控制 $\log^+|s([m]P)|$。输入 $y\ne0$ 时 V.4 的 $t\mid2(a+b)$ 给 $\log|D|\le2\mathrm h(s)+O(1)$，而输出横坐标整给 $s([m]P)$ 的分母整除 $|D|$。由 $\mathrm h(s)=6\widehat h(P)+O(1)$ 和 $\mathrm h(s([m]P))=6m^2\widehat h(P)+O(1)$，得到
$$
 6m^2\widehat h(P)\le 12\widehat h(P)+C(1+\widehat h(P))\log(2|m|)+O(1).
$$
次数固定时，Northcott 作用于 $\widehat h\le1$ 的有限集，给非扭点统一的正高度下界。因此非扭输入强迫 $|m|$ 有界，再对各个 $|m|\ge2$ 用 V.4。次数至多六的扭点也由 Northcott 有限，其 $s$ 与 $t\mid2(a+b)$ 给有限的全整输入；扭点的全体倍点自然只有有限种。$y=0$ 落在固定亏格一曲线上且都是二扭，由 Siegel 单列。本审稿没有提取显式常数。
