# 文献与公开状态

核查日期为 2026 年 12 月 2 日。公开材料仍将目标列为开放。截至查询日，未检出针对这个具体方程的完整公开证明。该结论描述可核实的公开记录。

| 一手材料 | 核查内容 |
| --- | --- |
| [Grechuk 的版本记录](https://arxiv.org/abs/2404.08518) 与 [v11 第 5 节表 6](https://arxiv.org/html/2404.08518v11#S5) | 最近修订在 2026-10-29。目标逐字列为表 6 的唯一大小为 22 的方程。Problem 4 要求列全整数解或证明无穷。 |
| [Grechuk 持续更新的 MathOverflow 问题](https://mathoverflow.net/questions/411958/on-the-smallest-open-diophantine-equations-beyond-hilberts-10-problem) | “Smallest open equations” 段使用 $u^2-uv^2+x^3-2=0$。取 $u=-z,v=y$ 即本题。文中已解的 $u(v^2-u)=x^3+2$ 的常数符号不同。 |
| [Epoch AI 的题目页和更新](https://epoch.ai/frontiermath/open-problems/small-diophantine) | 3 月 5 日更新列出三道已解题，分别含 $-z,+2$ 或含 $+x,\pm1$。均非本题。该页面的自动评测要求三个不同的 $x$ 且 $\lvert x\rvert>10^{50}$。这只是有限样本要求。 |
| [Grechuk、Go、Eisenberg，2026-11-23，v2](https://hexagonmath.org/pdf/2610.00531v2) | 引言和定理清单中 49 项由 25 条仿射曲线、5 个广义 Fermat 方程、9 条平面四次曲线与 10 个其他齐次方程组成。本题是非齐次仿射曲面。 |
| [Grechuk，2026-11-27，v2](https://hexagonmath.org/pdf/2610.00569v2) | 定理 A 需要独占某个单项式的一次变量，定理 B 的有约束多因子情形要求右端在至多二次扩张中完全分裂。原式不满足 A。写成 $u v=x^3-2$ 时 $x^3-2$ 在 $\mathbb Q$ 上不可约，且还须 $u+v$ 为平方。该文列明的七项应用亦不含本题。 |

检索使用了原式、变量交换及变号形式、作者姓名、FrontierMath 题名、2026-10-28 后的日期限定以及两篇 11 月论文原文。公开状态以作者条目与论文为主要依据。独立推导期间未打开第一阶段的本地档案，也未使用前代 AI 给出的具体证明或搜索方案。

## 证明中实际使用的外部结果

- Alvanos、Bilu、Poulakis 的定理 1.2 作用于一条固定的几何不可约仿射曲线，边界点按光滑射影模型的几何分支计算。底域为 $\mathbb Q$ 时，无穷整数点等价于几何亏格零、有非奇异整点，且无穷远处只有一个几何点或一对实二次共轭点。文中亦陈述 Siegel 对固定数域与固定有限赋值集的有限性定理。[原文](https://arxiv.org/abs/0907.2097)
- Hassett 的讲义给出光滑三次曲面过代数闭包的六点爆破模型与直线类。报告中用九组三条共轭直线计算的是本曲面在 $\mathbb Q$ 上的 Picard 群。[讲义第 1 节](https://www.math.brown.edu/bhassett/papers/Claylecture/CMIPhassett.pdf)
- 射影曲面有有理点，故采用 Segre–Kollár 单有理性定理。算术 Picard 数为一的光滑三次曲面在基域上非有理，是另一个定理。两者不涉及整数值的分母控制。[Kollár](https://arxiv.org/abs/math/0005146) · [Kollár、Smith、Corti 的相关章节](https://www.cambridge.org/core/books/abs/rational-and-nearly-rational-varieties/cubic-surfaces/8848ECFA4328B7AC44B006769746D649)
- LMFDB/Cremona 条目 256.b1 提供 $V^2=U^3-2U$ 在 $\mathbb Q$ 上的全群生成元 $(2,2),(0,0)$，导子 $256$，判别式 $512$。本轮从这些生成元直接算出模 $13$ 约化像。其余一般纤维的群由除子类证明。[曲线条目](https://www.lmfdb.org/EllipticCurve/Q/256/b/1) · [数据库可靠性说明](https://www.lmfdb.org/EllipticCurve/Q/Reliability)
- Browning、Wilsch 研究仿射三次曲面整点的密度启发式，其光滑 log K3 模型对边界有严格正规交叉等假设。本题的标准射影模型有尖点边界，报告未将该启发式用作无限性定理。[论文](https://arxiv.org/abs/2407.16315)
