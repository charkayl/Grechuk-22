# 第十一阶段数学签核

**原方程仍未解决。** 没有已证明的无限整点构造、绝对高度上界、有限候选整点清单或足以归结为已处理曲线的定理。以下等级按项目目标评估，不代表已确立文献首创性。

|评级|精确范围|证明状态|
|---|---|---|
|A|[XI.1](proofs/Fibre.md) 对任一 $s=x,y,z,z'=-z-y^2$，固定 s 的整点数有同一常数上界。两商三元组落在固定真闭集|Conditional · Internally reviewed。VQ 有理点版及经典输入|
|A|[XI.2](proofs/Moving_Centre.md) 任意有理 c，$s\ne c$，$h(P)\ll1+h(c)+\log\operatorname{rad}\vert \operatorname{num}(s-c)\vert $，无真闭例外|Conditional · Internally reviewed。VQ、X.48 和经典输入|
|A，作为 XI.2 的推论|[XI.3](proofs/Polynomial.md) 固定次数上限，系数可变，原整点高度受系数高度与非零值素支撑控制|Conditional · Internally reviewed。不是额外独立的原问题归约|
|B|[XI.5](proofs/Division.md) 单双端均有 $a\ge s(w-7n/9+\rho/3)$，尤其 $J\nmid X$|Unconditional · Internally reviewed。在明示的几何假设下|
|B|同页，保留 y 的二倍回整，$\operatorname{rad}\vert J\vert \ll\vert J\vert ^{14/15}$。排除平方自由及重复部分过小的无穷支|Conditional · Internally reviewed。X.130 固定曲线归约|
|B|[XI.4](proofs/Double_96.md)、[XI.6](proofs/Double_104.md) 排除单端 $n=21,27$。四纤维非平凡倍点输入输出点对按 $\vert x_{\rm out}\vert \le B$ 计 $O(B^{1/104})$|局部 Unconditional、计数 Conditional，均 Internally reviewed。计数需整数 abc、四项 HA、Siegel 与列明的历史归约|
|B|[两种紧化](Geometry_of_the_Surface.md)、[特定张量代入](Arithmetic_Tensor_Geometry.md)|Unconditional · Internally reviewed。几何和初等比较，不替外部大定理背书|
|C|[小范围枚举](checks/test.json)|Computational evidence，仅为恒等式与局部预算的回归检查|

所有高度为自然对数。rad 取不同有理素数的乘积，$\operatorname{rad}(1)=1$。没有把库存论文和第三方重放扩大为本项目的无条件证明。若不采纳 VQ，XI.1–3 的全局结论撤回。若不采纳 HA₄，仍保留 XI.5 的无条件几何限制和参数曲线的局部排除。各项核对见 [独审](Independent_Audit.md)。
