# 第十二阶段数学签核 · 2026-12-16

**原方程有限或无限仍未解决。** 目前能直接复核的下界为 $N(38)=249,\ N(T)\ge313$ 对 $T\ge160$。没有推出 $N(T)\to\infty$，也没有全体整数解的高度上界。这里 313 不是 $N(160)$ 的精确值。

评级沿用第十一阶段，按与项目目标的关系评估，不宣称文献首创。Internally reviewed 限于分开的代理重推、代码核查或反例检查，详见 [独立审查](Independent_Audit.md)。计算辅助的全称结论与单次数据分列。

|评级|命题|证明状态与范围|
|---|---|---|
|B|[XII.1](proofs/False_Hits.md) 自然盒内，任意增长模数与缩小实窗口的联合渐近，误差 $O_\epsilon(T^{19/3+\epsilon})$|Unconditional · Internally reviewed。给出了确定的非解数量|
|B|[XII.2](agent_review/Radical_and_Count.md) 任意有理中心的整数预算异常集 $\ll_\epsilon YX^\epsilon$，幂指数可达|Unconditional · Internally reviewed。对一般整数，另有 x 方向的真点上界|
|A|[XII.3](proofs/Moving_Budget.md) 一致低高度移动除子及乘积的重复素因子预算，例外 $O_\epsilon(T^{1/2+\epsilon})$。[四方向斜率](Moving_Centre_Extensions.md) 为 3、2、5、3|Conditional · Internally reviewed。VQ、VI.7、X.85 和经典输入。低高度上限函数和次数预先固定。不需 X.48；XI.2 的无例外版仍需 X.48|
|B|[XII.4](proofs/Two_Tangents.md) 两步投影切线有理规则的无穷命中必要范围 $6\le d\le91$，特殊上界 88；[代数覆盖](proofs/Algebraic_Slope.md) 给相对次数上界|高端 Unconditional · Internally reviewed，低端 Unconditional · Computer-assisted，另见 [模 2](agent_lit/Mod2.md)、[模 9](agent_lit/Mod9.md)。d 是偏移 P 的无穷极阶|
|B|[XII.5](Counting_Lower_Bounds.md) 非稠密时幂次及对数项加 $O(1)$ 的精确增长律，超平方根增长迫稠密|Unconditional implication · Internally reviewed。幂次门槛沿用 VI.7。未证明稠密与否|
|B|[XII.6](Division_Extensions.md) 任意次数二倍曲线缺陷逐类估计。按根基门槛 $>5/7,>3/4$ 得 $1/112,1/120$ 计数指数|局部 Unconditional，保留 y 的受限点对 Conditional · Internally reviewed。整数 abc、HA₄、Siegel 及 X.130 等。全体非平凡回整仍用 XI.6 的条件指数 $1/104$|
|C|[完整枚举和中心实验](Numerical_Experiments.md)|Computational evidence。已核对真点证据，完整性另依赖程序和确定性素性范围|
|启发式|[实积分与局部乘积](Local_Densities.md) 给候选斜率约 5.86515|实积分公式及素位分别有证明，乘积数值截至二百万。真实离散渐近 Open|

若撤回 VQ，则撤回 XII.3 及 XI.1–3 的相应依赖结论。若撤回四项假设，则 XII.6 的全体曲线归约不能使用。两者均不影响 XII.1、2、4 和显式整点证据。若暂缓沿用 VI.7，XII.5 保留增长律但撤去平方根门槛，XII.3 的统一例外指数也要重新估计。
