> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# The Search for an Infinite Integral Orbit

2026 年 12 月 3 日启动，12 月 6 日续算。目标方程为 $z^2+y^2z+x^3=2$。本目录保存第三阶段研究。此前四个项目目录按原件读取。

## 研究结论

**成果等级为第二等级。原方程的整数解有限性仍未判定。** 若一条有理定义、几何整的六次曲线含无穷整点，则它必在 $y\mapsto-y$ 下不变，在 13 处有良好参数模型，且没有几何三重点。结合第一阶段对称参数的 Faltings 定理，整个曲面上能承载无穷整点的六次像至多有限多条；其中是否有一条真实存在，仍然开放。[非对称六次曲线的完整证明](Nonsymmetric_Sextics.md)

对**任何给定的仿射有理点**，在全部可能成功的六次参数分支中，经过该点的候选可以由零维方程组有效求出。证明使用了 385 项参数曲线的一个特殊纤维。它也解释了为什么固定种子后的消元应当终止。在任一给定整数种子上，六次无穷轨道的存在性由此可判定。[III.10 的证明及计算方程](Genus_Zero_Sections.md) · [定理登记](Proven_Lemmas.md)

**适用于任意整种子的限制。** 如果上述曲线在归一化上有一个有理点，其像为整点，则这个整点必满足
$$x\equiv0\pmod8,\qquad z\equiv1\pmod8,\qquad y\ \text{为奇数}.$$
相应参数满足 $v_2(h)=-3$ 和 $v_3(h)\ge1$。正平方自由 $D$ 若给出无穷远点的实二次域 $\mathbb Q(\sqrt D)$，则 $D\equiv21\bmod36$。还要求 $y\equiv\pm1\bmod9$，且 $(x,z)$ 落在模 243 的 1053 对指定剩余类中。这些条件排除了所有整数 $h$ 和所有规范位置 $t=0$ 的种子。[III.15–III.16](Genus_Zero_Sections.md) · [二进复算](verify_dyadic.py) · [3 进复算](verify_triadic.py)

**范围结论。** 每个可用整种子必有 $\lvert x\rvert>33880$，允许任意有理参数位置和系数高度。种子要求有理归一化原像，光滑整点自动满足。对原有 $\lvert x\rvert\le4000$ 的 150 个整点，既有 142 个分支的全高度检查，也有只用模 8 和模 243 种子条件的短证明。[范围证明 III.17](Integral_Orbit_Candidates.md) · [短向量与种子复核](validate_anchor_data.py)

**新种子** $(-33880,1099,5661401)$ 是按 $\lvert x\rvert$ 递增通过上述模 8 和模 243 检验的第一例，另有 $y$ 变号。它在 $\mathbb Q_2,\mathbb Q_3,\mathbb Q_{13}$ 上各有满足几何要求的六次模型。两个 13 进分支都由全高度结果式和整数格证书排除，无法给出有理参数。局部模型和全局排除〔原档〕

**构造进展。** 一条有理六次像有光滑整点，但有六个不同的无穷远点。另一条在 56 次数域上构造的六次像具有正确的两个实二次共轭极点，然而其共轭方程排除了全部仿射有理点。一般情形的 Pell 单位迭代与保整条件已经写出。[两条曲线和迭代证明](Integral_Orbit_Candidates.md)

**全局参数。** 第一阶段 385 项及 509 项两个消元模型在归一化后双有理。将有理立方与临界值平方条件同时加入，得到亏格恰为 109 的曲线 $Z$。所有能成功的六次参数都给出 $Z(\mathbb Q)$ 的点。已检查的四个特殊纤维上只剩一个有理边界点。其他纤维的有理点、次数更高的轨道和整点是否稠密仍待解决。[III.13 的完整证明](High_Genus_Rational_Points.md)

## 文件入口

| 阅读目的 | 文件 |
|---|---|
| 研究进度、公开状态 |  · [文献](Literature.md) |
| 六次曲线、有限域退化、构造 | [亏格零截面](Genus_Zero_Sections.md) · [非对称六次](Nonsymmetric_Sextics.md) · [轨道候选](Integral_Orbit_Candidates.md) |
| 特殊纤维、有效性与跨 $x$ 的移动 | [高亏格有理点](High_Genus_Rational_Points.md) · [因子算术](Factor_Arithmetic.md) |
| 证明与验证 | [定理登记](Proven_Lemmas.md) · [可复现计算](Computational_Experiments.md) · [Lean 范围](Lean_Verification.md) |
| 继续研究 | [失败位置](Failed_Approaches.md) · [开放问题](Open_Problems.md) · 下一轮三项任务〔原档〕 |

本轮 7 条声明通过 Lean 4.19.0 内核核验，包括 6 个环恒等式及一条有理数无解命题。六次主定理、种子证书与参数覆盖的结论属于书面和计算辅助证明，尚待外部同行审阅。
