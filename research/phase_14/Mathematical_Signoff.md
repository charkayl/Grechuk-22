# 数学签核与依赖

本表记录截至本次检查点的内部核对。正式陈述、变量范围、证明、依赖及边界见各链接。独立逆向核查汇总在 [Independent_Audit](Independent_Audit.md)。所有无条件结论均在所列假设与权重内使用。没有证明原问题的有限性、无限性、稠密性或真实计数的任何正幂下界。

| 结果 | 证据类别 | 依赖和复核 |
|---|---|---|
| [非立方常数族的 Brauer 群、几何基本群](Brauer.md) | 无条件证明 | 光滑三次面、纯性、Kummer、Milnor、群上同调。[独立反审](Audit_Brauer.md) |
| [非稠密时横坐标在共同素数上遗漏](Audit_History.md) §2 | 无条件证明 | Siegel、单位定理、共同惯性、有限域曲线估计。不依赖 VI.7 |
| [非稠密时 N 至多根号级](Audit_History.md) §1 | 历史计算辅助定理的推论 | [VI.7 重放](../phase_13/agent_geo/VI7_Audit.md) 与 XII.5，未独立重遍历史全部程序 |
| [数域提升与固定三参数有限](Blind_Fibers.md) | 无条件，含有限计算 | Siegel、类数一、系数比较和模 13。[原程序](scripts/blind_check.py) 及 [异算法](scripts/crosscheck.py) |
| [乘积权绝对积分双边界](Absolute_Mass.md) | 无条件证明 | 两同次幂和的四矩、Poisson、解析函数边界零集。[反审与固定周期推广](Audit_Absolute_Mass.md) |
| [原格部分补弧的真实分子抵消](Absolute_Arcs.md) | 无条件证明 | Gauss、曲线估计、四次曲面截面及 Fu。该文附录反查齐次弧 |
| [齐次层主弧](Zero_Arcs.md) | 无条件证明，j=2 对照依赖 XIII.5 | [全素数幂与级数常数](Zero_Series_Audit.md)，数值界另用整数截断 |
| [偏移八的参数族与负项](Resonance.md) | 无条件证明 | CRT、Mertens、混合和。[同余类加强](Residue_Zero.md) 及 [端点边界](Audit_Resonance.md) |
| [排除指定偏移](Repair.md) | 无条件证明 | 三次置换、大筛、[二维补全和变体](Repair_Audit.md)。高阶乘子用下列 Burgess 引理 |
| [两种非负短频](Short_Phase.md)、[二维加强](Audit_Filter.md)、[两素数](Two_Prime.md) | 无条件检测式或单侧比较 | Fu、有限三角核、[二次复核和低频](Audit_Two.md)。不得将可能漏掉真点的权当作计数等式 |
| [保护全体真平方](All_Squares.md) | 无条件等式和低频估计 | [反审](Audit_Two.md) §6–7，Norton 形式 Burgess、Bonferroni、双变量差分 |
| [真实因子对配矩及平方 theta 主弧](Divisor_Square_Arcs.md) | 历史无条件解析估计的推论 | XIII 三元组系列及 X.64–65，依赖见正文。删除反例不排除非线性或整数权方法 |
| [实积分、素位系数及独立模型](Audit_History.md) §3–5 | 连续、局部模型内的证明 | [XIII.7 区间证书](../phase_13/Singular_Series.md)，依赖 X.64–65。外推离散渐近为启发式 |
| [显式整数点](Numerical_Experiments.md) | 计算辅助下界 | [表](checks/final/witnesses.csv) 与 [独立核验](Audit_Large.md)。两次预登记、两轮筛选，完整性只继承至 100 |
| [单侧门槛](Fixed_Target_Gap.md) | 条件推论 | 正权逃逸、实际相位等式及非稠密上界。没有证明条件满足 |

## 证明使用顺序

先选原格或 w 格，再固定实权和精确目标。原格的正主弧不自动适用于改变后的弧、权和格。绝对值障碍无需猜想。要使用密度判据，必须先给真整数点的增长、投影覆盖或无理增长斜率，再调用相应定理。齐次族、假样本、近平方、独立局部模型均无此资格。

## 反例和未通过的强化

* 把 $5.86515$ 当作已证常数或完整 Euler 积都不成立。全积本身条件收敛。
* 不能把齐次负项估计直接外推至原短表端点。恢复零频主项也不能保证原有符号权在真点为正。
* 不对随 T 增长的联合掩码使用绝对积分的固定周期结论。
* 不能用原始 $mD/(pq)$ 扭曲套用只含线性 x 扭曲的曲率界。主稿采用先移周期的证明。
* 固定三参数提升有限不产生参数的一致上界。有限下降无额外障碍也不给无穷整点。
* 两轮光滑筛均实际遗漏旧点。任何将新四盒标为精确的说法均未通过。
