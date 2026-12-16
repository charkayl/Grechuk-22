> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Project Grechuk 22　Phase IX · Primitive Integral Points

2026 年 12 月 14 日。研究 $z^2+y^2z+x^3=2$ 的整数解。**本轮未判定整数解有限还是无限。项目自评 B 级。** 未发现已公开、可独立核实的总解决证明。见[文献核对](Literature.md)。

## 对全体点最直接的结果

设 $R(x)$ 为给定 $x$ 的所有有序整数对 $(y,z)$ 的数目。对任意固定实数 $k\ge1$，[IX.5](Integral_Point_Counting.md) 给出
$$
 \sum_{|x|\le N}R(x)^k\ll_k N .
$$
证明使用平方和对因子分配施加的二次特征方程、上界筛及双线性和。决定性步骤是把素数间的符号按块平均，并在高矩中只为跨块的秩亏损付出代价。该结论不要求这些点能由曲线或倍点操作产生。原始点满足同一上界。它没有提供无界的下界。

原始的含义限于四纤维倍点，扭点重复也计生成。[直接判据](Primitive_Point_Criteria.md) 与完整前驱算法在 $|x|\le5000$ 分类得 158 点，其中 148 原始、10 生成。各自按对称合并为 37 类和 3 类。这个样本中的所有有理前驱都已查到闭包。

## 其他可直接使用的成果

* [IX.11](General_Odd_Multiplication.md) 对 $rd$ 由预先固定的有限素数集支持的任意非扭奇倍整步，给出跨底数和倍数的有效有限性。[IX.8–9](Cubic_Field_Descent.md) 单独处理固定平方类。
* [IX.12–14、23](Two_Step_Descent.md) 把整点先沿 $x$ 奇倍到非整点、再沿保留因子偶倍回整的问题降成显式除数检查。第一步绝对倍数为 $3,5,7,9,11,13$ 均已排除。一般固定 $n$ 有效有限。
* [IX.18–19](Rational_Predecessor_Trees.md) 允许有理中间点，深度 $o(\sqrt{\log N\log\log N})$ 的非空路径仍满足 $O_\epsilon(N^{3/4+\epsilon})$ 的总数上界，忽略同一条边的重复倍数标签。
* [IX.16–17](Degree12_Nonsymmetric_Quartic.md) 给出 $C\ne0$ 四次投影要求的七次指数平方，并在所有系数高度下排除另有 $y$ 变号对称的双端 $(4,2,6)$ 候选。一般非对称族未决。
* [IX.20–22](New_Integral_Constructions.md) 研究因子曲面的多项式变换。若差商由周期表中各非恒零的整系数多项式决定且逐步合法，投影只能循环。非周期的任意非零换因子差商串若访问无穷多不同点，在尾部每 100 步至少一次 $k\ge12$。

## 入口

[定理表](Proven_Lemmas.md) · [独立审计](Independent_Audit.md) · [复现命令](Computational_Certificates.md) · [未闭合路线](Failed_Approaches.md) · 下一步〔原档〕

本目录之外的历史证明保持原状。压缩包单独解压时，历史链接需要原有同级目录，核心复现可独立执行。
