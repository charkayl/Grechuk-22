# 文献核对　2026 年 12 月 14 日

## 原题的公开状态

[Grechuk，Cubic Diophantine equations: integer solutions beyond direct search，版本记录](https://arxiv.org/abs/2612.06358) 显示 2026 年 11 月 30 日提交。其 [Problem 1.3](https://arxiv.org/html/2612.06358v1#S1) 问整数解有限还是无限。[第 8 节](https://arxiv.org/html/2612.06358v1#S8) 明确列出 $z^2+y^2z+P(x)=0,\ P(x)=x^3-2$ 这一实例为待解，文中记录的是无穷性猜想。助理与主代理分开检索，未找到之后可核实的完整证明。检索覆盖有限，不能据此证明无人解决，也未确认本轮各个引理的全球首创性。

另核对 [Grechuk 问题清单 v12 的式 (5)](https://arxiv.org/html/2404.08518v12) 及[修订日期](https://arxiv.org/abs/2404.08518)。2026 年 12 月 7 日的第 12 版把目标方程列为大小 22 的明确开放实例，并直接说明尚不知整解有限还是无限。[Browning–Wilsch 关于三次曲面整点的启发与数值](https://arxiv.org/abs/2407.16315) 解释若干几何和高度因素；本项目按 $|x|$ 截断，无条件证明中未使用其预测。

## IX.2–IX.5 的分析数论输入

1. [Garcia–Lee，Unconditional Explicit Mertens' Theorems for Number Fields and Dedekind Zeta Residue Bounds，定理 1](https://arxiv.org/abs/2007.10313)。固定三次域，取素理想倒范数之和，主项为 $\log\log T$。高剩余次数项收敛，2、3 单列。这里用无条件版，避免误用另一篇有 GRH 前提的显式估计。
2. [Fouvry–Klüners，On the negative Pell equation，第 35 页引理 33](https://www.imo.universite-paris-saclay.fr/~etienne.fouvry/prepublications/OnthenegativePellequationpdf.pdf#page=35)。奇平方自由支撑、任意有界可分系数的 Jacobi 双线性和，界为 $MN(M^{-1/2+\epsilon}+N^{-1/2+\epsilon})$ 乘依赖 $\epsilon$ 的常数。逐边固定其余变量后应用，允许两盒极不相称。只引用此引理，不引用该文关于判别式平均的分布结论。
3. Montgomery–Vaughan 的 Brun–Titchmarsh 不等式，见[显式表述，定理 2.5](https://personal.math.ubc.ca/~dghioca/papers/plane_curves_giving_rise_to_blocking_sets.pdf#page=6)。模 $R$ 的既约类，$T>R$，上界 $2T/(\varphi(R)\log(T/R))$。IX.4 只在 $\log R=o(\log T)$ 使用。也可用 [Brun–Titchmarsh 一般形式 (1.2)](https://arxiv.org/html/2404.01003v1#S1)，将五个消去向量改成依赖绝对常数的固定个数。

Hooley 关于[三次多项式无平方因子值](https://doi.org/10.1515/crll.1968.229.147) 的工作与这里的问题相关。即使知道无平方因子值占正比例，也没有保证因子和为平方。IX.2 的高次部分除数矩用短乘积分组直接证明，不依赖对大平方因子出现概率的猜测，也不依赖移用普通整数上的随机矩阵模型。

## 数域、倍点与局部几何

* [LMFDB 的三次域 3.1.108.1](https://www.lmfdb.org/NumberField/3.1.108.1) 用于核对不变量，整数环、单位、类数证明在 [IX.8](Cubic_Field_Descent.md)。
* [Alvarado 等，A robust implementation for solving the S-unit equation and several applications](https://arxiv.org/abs/1903.00977) 和 [SageMath 解算器说明](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/number_field/S_unit_solver.html)。数域与含所有无穷位的有限位集须先确定，才能有效求 $U+V=1$。IX.9、IX.11 逐个建立此条件。本文证明问题可有效归约，不主张实际运行过全部求解。
* [Silverman，The Arithmetic of Elliptic Curves](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) 的 III 章是群律、乘法次数、除法多项式依据，第 V 章给有限域点数界。另见 [Stange，Integral points on elliptic curves and explicit valuations of division polynomials](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/41542AA1CA680CB762422184B9DAE66C/S0008414X00004466a.pdf/integral_points_on_elliptic_curves_and_explicit_valuations_of_division_polynomials.pdf)。IX.13 特别说明良约化时也允许特征整除倍数。
* [Phase VIII 模 13 首次整约化](../phase_08/Degree12_Conic_Exclusion.md) 的具体表属于 Vieta 商。IX.17 使用独立的变号商、另一个模 13 表和两个局部盘。仅继承紧化、极阶及种子条件。
