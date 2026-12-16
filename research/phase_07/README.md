> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Grechuk 22 · Phase VII · Beyond Fixed Complexity

2026 年 12 月 14 日。研究对象为 $S:\ z^2+y^2z+x^3=2$ 的整数点。

**全局问题未解决。本阶段按项目标准达到 A 级。** 最主要结果覆盖全部长度、全部整数倍数和任意有理中间点。另有一条 B 级计算辅助判定，完整排除指定十二次双极点分支。

## 两条主结果

**[VII.9　无界混合倍点](All_Multipliers.md)**　对保留 $z$ 或 $z'=-z-y^2$ 的非零整数倍点、Vieta 对合及 $y$ 变号组成的任何有限词，若每步仿射有定义，起终点都整，并含一次绝对值至少二的倍点，则所有这些词实际访问的有理点合起来只有有限多个。起点也可变化。不能给出由这些操作访问无穷多个不同整数点的轨道。证明没有提取显式高度界。[有限生成集证明](Unbounded_Integral_Dynamics.md) 单独达到 A 级，不依赖复乘椭圆对数下界。

**[VII.21　十二次 (5,6,3)](Degree12_Effective_Enumeration.md)**　在两个极点上各有 $x,y,z$ 极阶 $5,6,3$ 的有理参数化，不可能有 19 进有理整种子。因此该型不能承载无穷整数点。以局部判定取代逐条求解特征零几何像后再查种子。没有枚举全部无种子几何像。另三种双极点类型、部分单极点类型和更高次情形仍开放。

## 阅读和复算

*  · [25 项定理登记](Proven_Lemmas.md) · [公开文献状态](Literature.md)
* [局部反例](Integral_Orbit_Candidates.md) · [对称提升](General_Symmetry_Lifting.md) · [跨次数初式](Cross_Degree_Obstruction.md)
* [其他十二次类型](Degree12_Remaining_Types.md) · [$x$ 纤维的大平方因子与零密度](Global_Integral_Points.md)
* [核验说明](Computational_Certificates.md) · [独立审稿和边界](Independent_Audit.md)
* 下一步〔原档〕 · [开放问题](Open_Problems.md) · [失败路线](Failed_Approaches.md)

证据为本项目证明、计算辅助证明及独立内部复核，未经外部同行评审或新增 Lean 内核验证。旧阶段资料只读。
