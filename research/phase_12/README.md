# Grechuk 22 · Phase XII

**整数解有限或无限尚无证明。** 本期对 $z^2+y^2z+x^3-2=0$ 采用自然盒 $|x|\le T^4,|y|\le T^3$，按不同 $(x,y)$ 计 N。已得 $N(38)=249,\ N(160)\ge313$。前者为完整盒，后者为显式见证下界。

[数学签核](Mathematical_Signoff.md) · [独立审查](Independent_Audit.md) · [定理依赖](Theorem_Dependency_Graph.md) · [接续点](NEXT_SESSION.md)

![累计数与模型差](checks/T38/counts.png)

|问题|研究结果|
|---|---|
|原式上是否有发散下界|[计数与非稠密增长律](Counting_Lower_Bounds.md)、[近似命中为何失效](proofs/False_Hits.md)|
|候选线性系数从何而来|[局部密度](Local_Densities.md)、[数值范围](Numerical_Experiments.md)、[原始轨道](checks/T38/enriched.csv)|
|如何从投影回到平方|[论文和构造](Infinite_Constructions.md)、[两次移动切线](proofs/Two_Tangents.md)、[代数覆盖](proofs/Algebraic_Slope.md)|
|有理中心的能力|[代价分布](Moving_Centre_Extensions.md)、[条件联合预算](proofs/Moving_Budget.md)|
|二倍回整|[任意次数与根基门槛](Division_Extensions.md)|

[研究策略](Research_Strategy.md) · [未奏效的方法](Failed_Approaches.md) · [复现说明](../../verification/README.md)

本目录运行 `python -B scripts/verify.py` 可只读复核见证。审查为项目内部 AI 交叉复核。完整枚举依赖搜索算法，见证回代仅检验已列出的点。

## English guide

**Status: Open — Partial Results Only**

[Results and assumptions](../../docs/main_results.md) · [Internal audit](Independent_Audit.md) · [Reproduction](../../verification/README.md)

Each signed pair $(x,y)$ admitting an integral $z$ is counted once. The complete box at $T=38$ has 249 pairs. Including points outside its vertical cutoff gives 313 witnesses by $T=160$. The dashed line in the plot is a heuristic with a truncated prime product.
