# 公开文献与证明依据

2026 年 12 月 3 日初查，12 月 4 日、6 日复核。按目标方程、$H=22$、Grechuk、FrontierMath 及近期论文检索。12 月 6 日复读作者表 6、出题方的已解清单与问题跟踪条目，仍未检出针对 $z^2+y^2z+x^3-2=0$ 的完整公开解答。这是所能核实的公开状态。[Open Diophantine Tracker](https://jagbanwa.github.io/OpenDiophantineTracker/)

| 来源 | 与本题的关系 |
|---|---|
| Grechuk，A systematic approach to Diophantine equations: open problems | arXiv v11 最近修订于 2026-10-29。第 5 节表 6 的 $H=22$ 行正是目标方程。作者还维护了按等价形式列出问题的公开页。[版本记录](https://arxiv.org/abs/2404.08518) · [表 6](https://arxiv.org/html/2404.08518v11#S5) · [作者维护页](https://mathoverflow.net/questions/411958/on-the-smallest-open-diophantine-equations-beyond-hilberts-10-problem) |
| Epoch AI，Large Integer Solutions to a Cubic Diophantine Equation | 官方列出本式。3 月更新列出的三条已解方程有不同的一次项或常数项；其评测接受三个不同的超大 $x$。本研究所需的是无穷性或全局有限性的证明。[原题与更新](https://epoch.ai/frontiermath/open-problems/small-diophantine) |
| Grechuk、Go、Eisenberg，Long solutions to small equations；Grechuk，Polynomial parametrizations for two classes of Diophantine equations | 11 月论文的 49 条结论分属仿射曲线、广义 Fermat、平面四次及其他齐次方程。另一篇的多因子参数化有相应分裂域及变量条件，$x^3-2$ 为不可约三次且本题另有平方和限制。所列应用中均未发现本式。[11 月 23 日论文](https://hexagonmath.org/pdf/2610.00531v2) · [另一篇作者原文](https://hexagonmath.org/2610.00569v2) |

## 本阶段用到的定理

- Alvanos、Bilu、Poulakis 的定理 1.2 针对固定数域上的一条几何不可约仿射曲线及其光滑射影归一化。用在 $\mathbb Q,\mathbb Z$，两实二次共轭极点与非奇异整种子给出亏格零曲线的无限性判据。Siegel 排除正亏格或超过两个几何无穷远点的固定曲线。[论文原文](https://arxiv.org/pdf/0907.2097)
- Stacks Project 54.4.3 对正则二维源、固有目标的有理映射，允许在不确定点依次作闭点吹起以消解。这里取 $\mathbb P^1$ 在离散赋值环上的模型，泛纤维映射处处定义，吹起中心全在特殊纤维。[定理](https://stacks.math.columbia.edu/tag/0C5H)
- 光滑三次曲面的 27 条直线生成几何 Picard 群，交配对非退化。项目已有本曲面九组三线及在 13 处的显式描述。本轮在 $\mathbb F_{13}$ 和 $\mathbb F_{169}$ 上使用相同的三循环。[Hassett 讲义](https://www.math.brown.edu/bhassett/papers/Claylecture/CMIPhassett.pdf) · [本曲面的直线公式](../phase_01/RoundTwoGeometry.md)
- Faltings 定理给数域上光滑射影几何整、亏格大于一的曲线的有理点有限性。这里的两个参数模型由专审给出，使用范围限于所述对称参数。[原论文](https://doi.org/10.1007/BF01388432) · [适用假设](../pell_audit/Geometry.md)
- 统一 Runge 定理允许 $S$ 随点变化，条件为含无穷位的 $|S|$ 严格小于所用有理函数的极点 Galois 轨道数。本阶段在 $X$ 上数出六轨道。[Levin，定理 1.3](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.634.pdf#page=3)
- Riemann–Hurwitz 用在特征零的光滑射影几何整曲线之间的有限可分映射。III.13 先证函数域相等，再在归一化上计算分歧点，分别由两种开根顺序得到亏格 109。[Stacks Project](https://stacks.math.columbia.edu/tag/0C1B)
