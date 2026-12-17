# Phase XIV · Global counting

**Status: Open — Partial Results Only**

[阶段报告](PhaseXIV_Report.md) · [数学签核](Mathematical_Signoff.md) · [内部复核](Independent_Audit.md) · [复算](Reproduction.md) · [后续研究](NEXT_SESSION.md)

This is the C08 snapshot of 17 December 2026. The manuscripts are internal AI-assisted work. See the [English results and hypotheses](../../docs/main_results.md#phase-xiv) and [verification guide](../../verification/README.md#phase-xiv).

$N(T)$ counts distinct signed pairs $(x,y)$ admitting integral $z$ in the closed box $\lvert x\rvert\le T^4$, $\lvert y\rvert\le T^3$. Each pair has two roots in $z$. The exact counts through 100 come from [Phase XIII](../phase_13/Numerical_Experiments.md). Both smoothness filters missed previously known points.

| $T$ | Verified pairs | Verified triples | Status |
|---|---:|---:|---|
| 100 | 579 | 1,158 | Exact |
| 120 | 697 | 1,394 | Lower bound |
| 140 | 781 | 1,562 | Lower bound |
| 160 | 883 | 1,766 | Lower bound |
| 200 | 1,099 | 2,198 | Lower bound |

[Final witnesses](checks/final/witnesses.csv) · [Counts at all 200 heights](checks/final/counts.csv) · [Filter comparison](checks/final/cutoffs.csv) · [Independent numerical audit](Audit_Large.md)

Run `python -B scripts/verify.py` from this directory. It verifies the listed solutions and reconstructs the counts without external packages.

## 阅读顺序

先读[阶段报告](PhaseXIV_Report.md)及[固定目标的缺口](Fixed_Target_Gap.md)。[最终见证](checks/final/witnesses.csv)合并了历史点和两轮筛选的命中。第二轮仍漏掉 8 条历史轨道，四个新高度均只给下界。计数标签 `lower` 表示下界，`exact` 表示由第十三阶段继承的完整枚举。

- [绝对积分](Absolute_Mass.md)与[同分母抵消](Absolute_Arcs.md)分别讨论两种求和方式。
- [偏移八](Resonance.md)与[齐次主弧](Zero_Arcs.md)研究相邻水平的干扰。[保留真平方的公式](All_Squares.md)仍有未控制的非零频率。
- [因子对统计](Divisor_Square_Arcs.md)给出删除近平方后仍可匹配指定统计量的例子。
- [Brauer 群](Brauer.md)、[横坐标共同遗漏](Audit_History.md)和[固定三参数有限性](Blind_Fibers.md)均未判定全体整数解的有限性。

本目录根据[原报告](PhaseXIV_Report.md)整理。独立审查均为项目内部 AI 复核，未经外部同行评审。
