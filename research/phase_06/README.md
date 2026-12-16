> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Project Grechuk 22 · Phase VI · The Last Nonic

2026-12-14，上海。研究对象为 $S:z^2+y^2z+x^3-2=0$ 的原坐标整数点。

## 本轮判定

**A级，计算辅助证明。** 对每条有理定义的几何整射影九次曲线，其在本曲面原仿射图内的整数点有限。带 7 进和 13 进整种子的非常数有理多项式参数化必须满足 $\deg x\ge8$。进而，任何固定的总次数至多三、在曲面上不恒为零的额外多项式关系，都只能容纳有限多个整点。原方程整数点集的有限性或无限性仍未判定。

[主证明 VI.3–8](Global_Nonic_Obstruction.md) 的核心在于把局部种子转成对同一组有理系数的互斥条件。首次等号和首个高次项追平分别禁止两类降次。模 7 满次模型只剩两条，两枚三阶行列式均为 6，强制每个特征零提升具有中心反射对称。模 13 的正规剩余解全部被反射两两交换。矛盾不依赖参数高度。

| 阅读目标 | 入口 |
|---|---|
| 定理编号、证据和三次关系推论 | [VI.1–16](Proven_Lemmas.md) |
| 中心坐标和固定点 | [三次截面](Cubic_Section_Reduction.md) · [Vieta 商](Vieta_Quotient.md) |
| 唯一相关几何分量与覆盖 | [函数域和 24 次扩张](Nonic_Parameter_Space.md) · [到 r 的次数至少 18](Nonic_Ramification.md) |
| 局部参数及构造边界 | [有理参数](Rational_Parameter_Search.md) · [失败记录](Failed_Approaches.md) |
| 倍点间允许分母、十二次候选 | [动力学](Mixed_Integral_Dynamics.md) · [双极点](Degree12_Continuation.md) |
| 核验 | [计算入口](Computational_Certificates.md) · [独立审计](Independent_Audit.md) · [文献](Literature.md) |
| 接续 |  · 下一轮〔原档〕 |

本轮新有限域证书和辅助几何证书已分别复跑。历史目录只读。理论依赖包括前五阶段已登记的结果和修复后的有限域程序。无 Lean 内核核验或外部同行评审。
