# Grechuk-22

**Status: Open — Partial Results Only**

**原问题仍然开放，目前只有部分结果。** [English](README.md) · [主要结论与条件](docs/main_results.md) · [证明依赖](docs/theorem_dependency.md) · [复现说明](verification/README.md)

丢番图方程

$$
z^2+y^2z+x^3-2=0,\qquad (x,y,z)\in\mathbb Z^3
$$

的整数解有穷还是无穷？

Grechuk 在[开放问题清单 v12 的式（5）](https://arxiv.org/pdf/2404.08518v12#page=3)列出此方程。22 表示大小 $H$。[三次方程论文的 Problem 1.3](https://arxiv.org/html/2612.06358v1#S1)给出有限性问题。截至 2026 年 12 月 17 日，未查到可核实的公开总解。[编号及文献](docs/bibliography.md)

## 第十五阶段 · v0.6.0

**一个高度区间内哪怕只有一个解，能否检测出来？** 令 $H(x,y)=\max(\lvert x\rvert^{1/4},\lvert y\rvert^{1/3})$。[全壳判据第 5 节](research/phase_15/Hard_Box_Phases.md)给出一组按素数定义的有符号和。对充分大的 $T$，壳 $T<H(x,y)\le2T$ 内有解，当且仅当至少一个和的绝对值超过 $1/2$。

小判别式部分需要读取超过一个周期的数据。**仍未证明无穷多个壳非空。** [非零相位抵消](research/phase_15/Prime_Phases.md)没有控制零相位。[整数割线计算](research/phase_15/Integral_Secant_Graph.md)表明，在指定规则及本原方向分量 $\lvert b\rvert\le64$ 的限制下，34 个点形成封闭集。下列计数界保持不变。

[阶段报告](research/phase_15/PhaseXV_Report.md) · [结论和条件](docs/main_results.md#phase-xv) · [内部复核](research/phase_15/Independent_Audit.md) · [十项复算](verification/README.md#phase-xv)

## 第十四阶段 · v0.5.0

[最终见证表](research/phase_14/checks/final/witnesses.csv)在 $T=200$ 的范围内给出 **1,099 个不同的带符号数对、2,198 个不同的有序三元组**。$N(T)$ 统计满足 $\lvert x\rvert\le T^4$、$\lvert y\rvert\le T^3$ 且存在整数 $z$ 的数对 $(x,y)$，不限制 $z$ 的大小。

| $T$ | 100 | 120 | 140 | 160 | 200 |
|---|---:|---:|---:|---:|---:|
| $N(T)$ | 579 | $\ge697$ | $\ge781$ | $\ge883$ | $\ge1099$ |

**完整枚举仍截至 $T=100$。** 第二轮筛选仍漏掉 8 条历史轨道，[合并计数](research/phase_14/checks/final/counts.csv)已将它们计入。四个新高度只给出下界，尚未证明计数随高度无界增长。

本阶段给出[绝对值积分的双边界](research/phase_14/Absolute_Mass.md)，并证明[部分素分母弧上的分子抵消](research/phase_14/Absolute_Arcs.md)。全体补弧的有符号贡献仍未知。[纯三次数域提升](research/phase_14/Blind_Fibers.md)给出每组固定三参数的有限性，参数本身仍可变化。

[阶段报告](research/phase_14/PhaseXIV_Report.md) · [数学签核](research/phase_14/Mathematical_Signoff.md) · [内部复核](research/phase_14/Independent_Audit.md) · [复算说明](research/phase_14/Reproduction.md)

## 第十三阶段 · v0.4.0（历史计数）

[第十三阶段](research/phase_13/README.md)按不同的带符号数对 $(x,y)$ 计数。要求 $\lvert x\rvert\le T^4$、$\lvert y\rvert\le T^3$ 且存在整数 $z$，不限制 $z$ 的大小。每个数对恰好对应两个有序三元组。

| $T$ | 数对数 $N(T)$ | 有序三元组 | 证据 |
|---|---:|---:|---|
| 100 | 579 | 1,158 | [完整枚举](research/phase_13/checks/T100/counts.csv) |
| 128 | 至少 657 | 至少 1,314 | [显式见证](research/phase_13/checks/T100/T160_witness.csv) |
| 160 | 至少 681 | 至少 1,362 | [显式见证](research/phase_13/checks/T100/T160_witness.csv) |

后两行未做完整枚举。[XIII.22](research/phase_13/All_Pencil_Sections.md) 给出每个有理平面笔的每条有理截面上整点有限，尚无法控制所有截面的并集。[XIII.36](research/phase_13/agent_analytic/Triple_NoSquares.md) 表明，删去全部真平方命中后，既有的因子三元组同余分布估计仍成立。原问题仍缺随高度发散的整点下界。

[研究总览](research/phase_13/PhaseXIII_Report.md) · [数学签核至 XIII.60](research/phase_13/Mathematical_Signoff.md) · [内部复核](research/phase_13/Independent_Audit.md) · [复现说明](research/phase_13/Reproduction.md)

## 第十二阶段 · v0.3.0（历史计数）

[本阶段](research/phase_12/README.md)用 $N(T)$ 统计满足 $\lvert x\rvert\le T^4$、$\lvert y\rvert\le T^3$ 且存在整数 $z$ 的不同数对 $(x,y)$。保留 $y$ 的正负号，零只计一次，$z$ 不限高。

| 范围 | 带符号数对 | 有序三元组 | 依据 |
|---|---:|---:|---|
| $T=38$ | 249 | 498 | [完整枚举](research/phase_12/Numerical_Experiments.md) |
| $T\ge160$ | 至少 313 | 至少 626 | [逐点见证](research/phase_12/checks/T38/enriched.csv) |

保留第一行的 $x$ 范围并放开 $y$ 的限制，可以找到更多整点。它们在 $T=160$ 时全部进入计数范围，$N(160)$ 的精确值仍未知。[XII.1](research/phase_12/proofs/False_Hits.md) 量化通过同余筛的近似非解。[XII.5](research/phase_12/Counting_Lower_Bounds.md) 给出整点不 Zariski 稠密时的增长限制。目前尚未证明随 $T$ 发散的下界。

[六项结果与前提](research/phase_12/Mathematical_Signoff.md) · [内部复核](research/phase_12/Independent_Audit.md) · [复现计数](verification/README.md#phase-xii)

## 第十一阶段 · v0.2.0

在指定的截断 Vojta 不等式下，[XI.1](research/phase_11/proofs/Fibre.md) 给出四个方向的统一纤维点数上界。这个结论仍允许无穷多个纤维非空。另在整数 abc、四项 HA、Siegel 及历史归约等前提下，[XI.6](research/phase_11/proofs/Double_104.md) 将 $\lvert x_{\rm out}\rvert\le B$ 的非平凡倍点回整点对计数界改进为 $O(B^{1/104})$。该界只覆盖具有指定倍点前驱的情形。

[数学签核](research/phase_11/Mathematical_Signoff.md) · [项目内部复核](research/phase_11/Independent_Audit.md) · [有限样本](research/phase_11/checks/test.json)

## 已推进到哪里

令 $u=-z,\ v=z+y^2$，则 $uv=x^3-2,\ u+v=y^2$。每个固定 $x$ 只有有限个候选。要证明无穷性，必须在无穷多个不同的 $x$ 上使因子和恰为平方。[Lean 中的等价表述](research/phase_01/Proof.lean)采用另一套因子符号。

- [六次排除](research/phase_04/Mathematical_Signoff.md)和[九次排除](research/phase_06/Global_Nonic_Obstruction.md)均为计算辅助证明，适用于有理定义、几何整的固定射影曲线和原仿射坐标。[VI.9](research/phase_06/Proven_Lemmas.md)进一步排除每个固定的、在曲面上不恒为零的总次数至多三的附加关系承载无穷整点。不同关系的并集仍可能无穷。
- [VII.9](research/phase_07/All_Multipliers.md)处理只用指定两类纤维、首尾为整点且含非平凡倍乘的路径。[VIII.12](research/phase_08/Four_Fiber_Dynamics.md)给出四纤维的不同整终点计数上界。
- 以 $R(x)$ 计有序整数对 $(y,z)$，[IX.5](research/phase_09/Integral_Point_Counting.md)给出固定实数 $k\ge1$ 时的线性矩上界。[X.95](research/phase_10_continuation/proofs/Primitive_Six_Terms.md)在指定六项外部输入下改进为 $O_{k,\epsilon}(N^{3/4+\epsilon})$。这些上界不能证明整点无限或有限。
- [14X.19](research/phase_10/Full_Spectrum.md)给出等价的非负级数判据，敛散性未定。[IX.24 的有限证书](research/phase_09/certificates/lead/verify_fibers.json)在 $\lvert x\rvert\le5000$ 内记录 158 个有序整点，合并为 40 个对称轨道。按 [IX.1](research/phase_09/Primitive_Integral_Points.md) 的定义，148 个为原始点，10 个为生成点。

## 阶段索引

| 阶段 | 进展 |
|---|---|
| [I](research/phase_01/Theorem_Register.md) 与 [Pell 审查](research/pell_audit/AuditReport.md) | 因子分解、二次图像、参数曲线及若干 Lean 证明 |
| [II](research/phase_02/Proven_Lemmas.md) 与[联合审计](research/cross_stage/Unified_Theorem_Register.md) | Picard 群、固定平面和局部障碍 |
| [III](research/phase_03/Proven_Lemmas.md) | 六次对称性与整种子限制 |
| [IV](research/phase_04/Proven_Lemmas.md) | 六次排除和固定二次关系 |
| [V](research/phase_05/Proven_Lemmas.md) | 固定倍数与剩余九次型 |
| [VI](research/phase_06/Proven_Lemmas.md) | 九次排除和固定三次关系 |
| [VII](research/phase_07/Proven_Lemmas.md) | 无界倍数及双极点 $(5,6,3)$ 型 |
| [VIII](research/phase_08/Proven_Lemmas.md) | 四纤维末步计数和有理前驱 |
| [IX](research/phase_09/Proven_Lemmas.md) | 原始点与全体整点矩上界 |
| [X，12 月 14 日](research/phase_10/Proven_Lemmas.md) | 平方检测和频率和，引用前缀为 14X |
| [X，续期](research/phase_10_continuation/Proven_Lemmas.md) | 小理想、条件性高度估计及三进局部分析，收至 [X.139](research/phase_10_continuation/proofs/Local_Disc_Budget.md) |
| [XI](research/phase_11/README.md) | 统一纤维界、移动中心、整除条件与单端次数 21、27 的排除 |
| [XII](research/phase_12/Mathematical_Signoff.md) | 自然盒计数、近似非解、移动除子与两步切线限制 |
| [XIII](research/phase_13/PhaseXIII_Report.md) | 完整枚举至 100、固定目标估计、平面笔截面和双端模型限制 |
| [XIV](research/phase_14/README.md) | 全局计数、偏移平方、纯三次数域纤维与截至 200 的见证下界 |
| [XV](research/phase_15/README.md) | 全壳判据、平方类恢复、限定方向割线与固定三次数域 |

## 复现与参与

在仓库根目录使用 Python 3.12，保持断言开启。

```sh
python -B verification/verify.py quick
python -B verification/verify.py core
```

[验证指南](verification/README.md)列出扩展依赖、Lean 命令及未重跑部分。[机器可读索引](data/results.json)和[来源摘要](data/provenance.csv)用于追溯。历史文稿中的“〔原档〕”表示相应材料未随这版公开。旧版命令与待办以成文日期为准。

建议优先复核例外集、十二次曲线的局部假设和平方检测中的抵消。[开放问题](docs/open_problems.md) · [失败路线](docs/failed_approaches.md) · [研究计划](docs/research_roadmap.md) · [独立复核及贡献规范](CONTRIBUTING.md)

本项目为独立的 AI 辅助数学研究。AI 参与推导、编程、交叉审查和编辑。项目内部的 AI 复核不等同于正式同行评审。只有特定声明经过 Lean 内核核验。本项目不代表 Grechuk 本人。

建议引用 **charkayl, Grechuk-22, v0.6.0**，并注明命题号与文件路径。参见 [CITATION.cff](CITATION.cff) 和[参考文献](docs/bibliography.md)。[许可](LICENSE)为原创文稿及数据 CC BY 4.0，原创代码 MIT。
