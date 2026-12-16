# 资料核验与定理作用范围

核验日期为 2026 年 12 月 14 日。检索没有找到给出本方程全局判定的新公开证明。这是公开检索所得状态，不能排除未收录资料。项目内部结果不作为已发表结论引用。

## 原始问题

* [Grechuk，A systematic approach to Diophantine equations: open problems，版本记录](https://arxiv.org/abs/2404.08518) 显示本次查得的第 12 版修订于 2026 年 12 月 7 日。[v12 正文](https://arxiv.org/html/2404.08518v12)用于核对问题体系和版本。
* [Grechuk，Cubic Diophantine equations: integer solutions beyond direct search，第 8 节](https://arxiv.org/html/2612.06358v1#S8) 在讨论解集有限性时仍明确列出 $z^2+y^2z+P(x)=0,\ P=x^3-2$ 及另一个三次多项式。文中关于无限的猜测只作为背景。
* 研究助理检索记录〔原档〕 比较了固定曲线上的整点、函数域截面与单一动力系统的整点。上述两份 Grechuk 原文由主代理另行核读。

## 实际用到的外部工具

|输入|使用位置与边界|
|---|---|
|[Silverman，The Arithmetic of Elliptic Curves](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)|III.3 除法多项式、IV 和 VII 的形式群及 VIII 的高度。坏约化时只取确实成立的整系数结论。规范高度比较在固定曲线上使用。|
|[Evertse，p-adic Subspace Theorem，定理 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1)|VII.5 对固定有限处集合和固定代数线性式使用。VII.9 先取得绝对尾估计再固定截断。没有对每条路径变动的集合声称常数统一。|
|[Ably–Gaudron，2003，定理 1.1 的式 (6)](https://www.numdam.org/item/10.1016/j.crma.2003.09.018.pdf#page=3) 及 [Yap，推论 5.4](https://arxiv.org/pdf/2302.01562#page=22)|VII.7 在固定复乘曲线上取一个变化点和两个周期、一个线性式。关键是点高的一次依赖。VII.6 的独立路线不用这一项。|
|[Desjardins，式 (2) 和定理 2.4](https://arxiv.org/pdf/1610.07440#page=5)|VII.24 用 Hooley 的一元三次大素数平方尾估计。没有对任意高次多项式作无条件推广。|
|[Stacks Project，Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)|VII.11、20 对光滑射影归一化使用。正特征先分离纯不可分部分。|
|[第二阶段 Picard 证明](../phase_02/Proven_Lemmas.md) 和 [第三阶段有限域核查](../phase_03/Nonsymmetric_Sextics.md)|在 19 的二次扩域上重做 Frobenius 与拐切线判断。沿用的几何事实是光滑三次曲面的直线和 Picard 格结构，不沿用有理数域的不变群结论。|

Siegel 定理只用于固定曲线有限处整点和无限整点必需的亏格与边界条件。VII.24 的 abc 部分单独标作条件推论。没有用猜测的 Zariski 非稠密性或随底数变化的 Siegel 常数。
