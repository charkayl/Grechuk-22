# Grechuk 22 · 第十三阶段

**Status: Open — Partial Results Only**

[English summary and scope](../../docs/main_results.md#phase-xiii) · [Verification](../../verification/README.md#phase-xiii)

本版截至 C23 的 XIII.60。以签核表为准，未签核的补充笔记仅供复核。独立审查均为内部 AI 复核，未经外部同行评审。较早检查点的计数保留当时的搜索范围。

**原方程 $z^2+y^2z+x^3=2$ 的整数解有限或无限仍未解决。** 本阶段按不同 $(x,y)$ 计数，包含正负号和边界。完整盒得到 $N(38)=249,\ N(50)=313,\ N(64)=381,\ N(80)=455,\ N(90)=529,\ N(100)=579$。显式见证还给 $N(128)\ge657,\ N(160)\ge681$。

[研究总览](PhaseXIII_Report.md) · [复核入口](Reproduction.md) · [数学签核](Mathematical_Signoff.md) · [独立审查](Independent_Audit.md) · [依赖](Proof_Dependency_Graph.md) · [接续](NEXT_SESSION.md)

|方向|可复核结果|
|---|---|
|原始积分|[主弧与缺口](Fixed_Target_Counting.md)、[逐频绝对质量](Minor_Arc_Analysis.md)、[部分有符号抵消](agent_analytic/CommonDivisor.md)|
|变权积分|[单频](Reweighted_Arcs.md)、[双频](Dual_Arcs.md)、[撤权和符号障碍](Multiplier_Test.md)|
|自然密度|[无穷乘积](Singular_Series.md) 给模型系数约 5.864818，旧 5.86515 是有限截断|
|独立参数|[六次关联、投影计数、极小曲面与条件 VQ](Independent_Tangent_Parameters.md)|
|其他路径|[公开文献、构造](Alternative_Constructions.md)、[已知障碍](Failed_Approaches.md)|
|计算|[搜索与复现](Numerical_Experiments.md)、[累计表](checks/T100/counts.csv)、[闭盒真点](checks/T100/enriched.csv)、[160 见证](checks/T100/T160_witness.csv)|
|构造范围|[锥顶全排除](Vertex_Exclusion.md)、[比例接触有限性](Proportional_Contact.md)、[带标记种子](Seeded_Contact.md)、[交换对应](agent_analytic/Matrix_Exchange.md)|

从本目录运行 `python -B scripts/verify.py` 可只读检查分块及见证。见[研究策略](Research_Strategy.md)及[全库验证说明](../../verification/README.md)。

最新方法边界见 [全频正测试](Full_Frequency_Test.md)。对 $Q\le T^{4-\epsilon}$ 的主弧 Fourier 下逼近，有一类很强的限制，证明保留全部 y 频率。该结果没有排除整数点本身。

另有 [XIII.13 自由弦](Free_Chords.md) 和 [XIII.14 互素项](agent_analytic/Coprime.md)。前者给两条自由无穷方向弦的真实整终点路径次线性上界。后者在一个先验选取的分母子族上取得原始有符号抵消。

四次幂模数路线见 [共同平移与真窗口](Quartic_Target.md)、[固定中心低方向](agent_analytic/QuarticTangents.md)、[高方向强制负项](Centre_Packets.md)。见证表中有三个正素数 y 属于 $13\bmod24$。

平面笔的进展见 [基线碰边界](Boundary_Pencils.md) 和 [不碰边界](Multisection_Bound.md)。前者排除了每一条固定有理截面提供无穷整点。后者将这种截面的射影次数压到 30 以内，并给出任意多截面的相对次数界。

**[XIII.22 全部平面笔](All_Pencil_Sections.md)** 现已合并两种基线。每条能由两个有理线性形式的比值双有理参数化的曲线在原仿射图整点有限。证明有两份模 13 枚举实现。另有 [XIII.21](Multisection_Bound.md) 的全投影次数界。

从 C07 恢复后，新路线集中在 [三次值粗除子与真平方](Rough_Square_Test.md)、[因子重分配](Divisor_Transfer.md) 和 [变化分支中心的单端限制](Branch_Isolation.md)。选定的候选区内，只需获得无界的真平方命中即可同时推出无限和 Zariski 稠密。已证的正下界仅针对候选。

第九检查点新增 [XIII.27 两支实相位](agent_analytic/Irving_Cubic.md)、[XIII.28 双层筛](Coupled_Sieve.md) 与 [XIII.29 实际平方根的成组抵消](Simultaneous_Transfer.md)。第三项已修复初版的局部障碍。真平方计数尚无无界下界。

第十检查点取得 [过渡区间真点上界](Transition_Square_Sieve.md) 和 [全整数模数三次根分布](agent_analytic/Cubic_Weyl.md)。上界尚不涉及整个自然尺度，三次根也只是候选条件。

第十一检查点新增 [强化的二维分布](agent_analytic/Strong_Weyl.md) 和 [真实分解三元组的同余分布](Full_Triple_Distribution.md)。对新成果的范围及证明依赖，见签核和审查记录。

第十二至十五检查点给出 [删除真平方后同样的局部分布](agent_analytic/Triple_NoSquares.md)、[移动有理方向](Moving_Direction.md)、[截断除子和](agent_analytic/Divisor_975.md)、[两切线的加权行列式](Tangent_Determinant.md)、[低次迹限制](Tangent_Trace.md) 和 [全次数整值函数](Tangent_Jets.md)。固定种子的上界不外推至任意种子。新 [四次插值](agent_analytic/Quartic_Auxiliary.md) 从原点附近的种子得到已知整点。完整数值进度到 [100 盒](checks/T100/counts.csv)。

第十六至十九检查点的几何部分见 [锥顶排除](Vertex_Exclusion.md)、[比例接触](Proportional_Contact.md)、[剩余参数](Residual_Parameter_Check.md) 与 [逐模型判定](Pell_Inverse.md)。准确的数学范围、数值表及未决问题见 [总览](PhaseXIII_Report.md)。

**C19 后的关键更新。** [XIII.55](Proportional_Obstruction.md) 已用 3 进障碍排除比例接触模型的全部正规化整种子。找无穷解可跳过该支的高度搜索，直读 [剩余模型](Remaining_Contact.md)。

[XIII.60](Normal_Cone.md) 进一步排除了一整族 3 进整系数的 Laurent 恒等式，适用范围只需其迹、范数等四个整性条件和一个单位条件。见 [XIII.57](Trace_Mod9.md)、[精度反例](Moving_Moduli_Seed.md) 及 [迹零特例](Trace_Zero.md)。
