# Grechuk 22 · 第十一阶段

研究 $z^2+y^2z+x^3=2$。**未判定整数解有限还是无穷。**

阅读顺序为 [数学签核](Mathematical_Signoff.md)、[独立审查](Independent_Audit.md)、[依赖图](Theorem_Dependency_Graph.md)、[接续点](NEXT_SESSION.md)。下列整点定理均有条件，具体输入和证明分开保存。

1. [四方向统一纤维界](proofs/Fibre.md) 在同一个坐标值上比较两组解，用三条有理射影直线上的截断计数得到点数一致有界。
2. [移动中心定理](proofs/Moving_Centre.md) 对 $s=x,y,z,-z-y^2$ 及任意 $c=a/b$ 既约、$bs\ne a$，有 $h(P)\ll 1+h(c)+\log\operatorname{rad}|bs-a|$。[变系数多项式及高次幂](proofs/Polynomial.md) 给出应用。
3. [倍点整除限制](proofs/Division.md) 的几何部分对单端与双端所有次数成立。[n=21](proofs/Double_96.md) 与 [n=27](proofs/Double_104.md) 将指定倍点回整的条件计数指数从 1/72 改为 1/104。

## 证据与路线

[历史恢复](Historical_Results.md) · [外部版本](Literature_Audit.md) · [张量与谱高度](Arithmetic_Tensor_Geometry.md) · [整数 abc](Effective_ABC.md) · [截断 Vojta](Effective_Vojta.md) · [几何](Geometry_of_the_Surface.md)

[研究策略](Research_Strategy.md) · [无穷性检验](Alternative_Approaches.md) · [排错](Failed_Approaches.md) · [几何审查](agent_geo) · [文献与算术审查](agent_lit)

## Public edition · v0.2.0

**Status: Open — Partial Results Only**

The [English guide](../../docs/main_results.md#phase-xi) separates conditional height and counting results from the local arguments. Reviews are internal AI-assisted checks. This stage adds no new Lean proof.

[核验入口](checks/verify.py) · [有限样本](checks/test.json) · [稿源散列](checks/source_manifest.json) · [复现指南](../../verification/README.md)

从仓库根目录执行 `python -B verification/verify.py quick`。每次在临时副本中重放。原始档案的独立审查为项目内 AI 交叉复核。外部文稿仅保留版本、散列和链接。新稿中 15X 指第十阶段续期。旧稿所称“待审”请对照[签核范围](Mathematical_Signoff.md)。
