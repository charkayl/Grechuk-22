# 第九阶段定理登记

所有步骤要求仿射有定义，倍数标签按绝对值至少二，允许基本对称和 $x$ 模型二扭平移。$z'=-z-y^2,\ u=-z,\ v=-z',\ uv=A=x^3-2,\ g=\gcd(u,v)>0,\ (a,b)=(u/g,v/g)$。编号以本表为准。每条完整证明、额外非零条件和例外见链接正文。引理的“证明”表示数学推导，引文仍需满足文中列明的条件。“计算辅助”表示证明另依赖有限精确证书。无一项经过 Lean 内核。

|号|结论和假设|依据与状态|
|---|---|---|
|IX.1|任意 $d$ 为 $p\ge5,p\parallel A$ 的子积，$R(x)\le4\tau(\lvert A\rvert/d)2^{\nu_d}$，$\nu_d$ 是文中二次特征矩阵的零度。|[符号分配](Primitive_Integral_Points.md)，证明|
|IX.2|每个固定正整数矩，全除数矩均值至多对数幂，高次部分矩有界。短素数乘积截断尾界为 $\exp(-cu\log u)$，$u_0\le u\le2(\log\log N)^2$。|[分组和截断](Integral_Point_Counting.md)，证明|
|IX.3|在 $d\le N^{1/10},\omega(d)\le K\log\log N$ 的截断中，将核矩上界归约到有独立对角权的式 (7)。|[精确提升、上界筛](Integral_Point_Counting.md)，证明|
|IX.4|式 (7) 的归一化加权核矩对固定 $j,K$ 一致有界。|[双线性和与交叉秩](Integral_Point_Counting.md)，证明|
|IX.5|每个固定实数 $k\ge1$，所有 $\lvert x\rvert\le N$ 上 $R(x)^k$ 的和为 $O_k(N)$。换原始点解数同界，矩差 $O_{k,\epsilon}(N^{3/4+\epsilon})$。|[全矩](Integral_Point_Counting.md)，前半依 IX.1–4，差额另用 VIII.12，证明|
|IX.6|非扭奇倍整步本原因子变成 $(ar^4,bd^4)$，可交换，公因子除以 $(rd)^2>1$。输入公因子平方自由排除发出整步。目标 $y\ne0$ 且 $\lvert ab\rvert$ 无四次幂因子排除固定 $x$ 的全部前驱。|[方向](Primitive_Point_Criteria.md)，VIII.1、9、19，证明|
|IX.7|每个 $j=0$ 纤维，满足 (9) 即排除有理前驱。三项合并 IX.6 给原始性。|[一次素因子](Primitive_Point_Criteria.md)，VIII.22，证明|
|IX.8|三次域整数环、类数一、基本单位、唯一素理想方向及第四次幂提取。$y\ne0$ 时有 (11)。|[三次域](Cubic_Field_Descent.md)，证明|
|IX.9|给定有限个 $A$ 的带符号平方类，全体对应整点有效有限。|[三共轭差](Cubic_Field_Descent.md)，IX.8 与有效单位方程，证明|
|IX.10|三倍约分公因子在整输入上为 $1$ 或 $4$，$M_3\mid h$ 是整步判据，其素数都为 $\pm1\bmod12$ 且容许 2 的立方根。|[三倍](Triple_Multiplication.md)，VIII.19、IX.8，证明|
|IX.11|任意非扭奇倍整步，$rd$ 支撑落在预先给定的有限素数集则跨所有 $x,n$ 有效有限。素倍 $q$ 满足任一 $p\mid M_q$ 均有 $q\le p$。|[素支撑下降](General_Odd_Multiplication.md)，IX.6、9，证明|
|IX.12|整输入在 $x$ 奇倍后非整，再固定 $t$ 偶倍回整，必有 (12)，$x\ne0,\ m$ 奇。|[分母](Two_Step_Descent.md)，VIII.9、19，证明|
|IX.13|齐次除法多项式端值及 (14)，异奇偶互素时无共同约分。|[除法式](Two_Step_Descent.md)，证明|
|IX.14|IX.12 的 $m$ 满足 (15)、(16)，固定任意第一倍数或常数奇部平方因子有界时全部点组有效有限，不限第二偶倍数。|[整数除法检验](Two_Step_Descent.md)，IX.9、12、13，证明|
|IX.15|有理逆边 $B(P)\le(5/2)B(Q)+O(1)$。$xy(z-z')\ne0$ 且 $B$ 充分大时，两方向同时不增高只可能都是两个保留因子方向的二倍。|[跨方向高度](Global_Height_Descent.md)，VIII.22、27，证明|
|IX.16|双端 $(4,2,6),C\ne0$ 四次投影的平面模型无穷远 $\delta=3$，有理归一化要求有限 $\delta$ 和七、判别式次数十八及七次指数平方。|[平面模型](Degree12_Nonsymmetric_Quartic.md)，VIII.21，证明|
|IX.17|有理定义、几何整的上述十二次双端候选若受 $y\mapsto-y$ 保持则整点有限。|[变号商](Degree12_Nonsymmetric_Quartic.md)，V.12–14、VIII.21 及独立双表，计算辅助|
|IX.18|任意有理目标的全部直接前驱及标签有效可列，分支数有 (18) 上界。任意给定切换次数上界时完整前驱点集有效有限。|[有理逆树](Rational_Predecessor_Trees.md)，IX.15，证明|
|IX.19|深度 $1$ 至 $o(\sqrt{\log N\log\log N})$ 且末端整、$\lvert x_{\rm end}\rvert\le N$ 的不同有理点路径总数 $O_\epsilon(N^{3/4+\epsilon})$，不重复扭标签。|[增长深度](Rational_Predecessor_Trees.md)，VIII.12、IX.18，证明|
|IX.20|差商 $k=f_i(t)$ 循环使用有限个各非恒零的整系数多项式，若逐步交换且全程可提升整平方，投影必周期，周期态有效可列。|[逆置换](New_Integral_Constructions.md)，证明|
|IX.21|逐步交换，任意非零差商串若经过无穷多不同点，最终 $k>0$ 且不为平方。|[平方间距](New_Integral_Constructions.md)，证明|
|IX.22|同条件下充分靠后的每 100 步至少一次 $k\ge12$。|[同步模图](New_Integral_Constructions.md)，IX.21，计算辅助|
|IX.23|IX.12 的第一倍数绝对值为 $3,5,7,9,11,13$ 时无此类两步回整路径，第二步允许任意偶倍。|[双证书](Two_Step_Descent.md)，IX.12–14，计算辅助|
|IX.24|$\lvert x\rvert\le5000$ 全部 158 点中 148 原始，10 生成，指定集合的任意深度有理前驱均已覆盖。|[有限分类](Primitive_Point_Criteria.md)，VIII.27、IX.6–7，有限范围计算辅助|

**等级。** 以 IX.5 的原始点分布上界与 IX.11 的广泛有效下降评为 B 级。IX.17 只排除指定对称分支，IX.19 的深度不能任意增长。其余结构、有效算法和排除结果分别以具体范围使用。没有 S 级或 A 级全局结论。
