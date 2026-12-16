# 第五阶段定理登记

截至 2026-12-14。编号为本项目内部使用。以下“整”均按 $x,y,z\in\mathbb Z$ 解释，局部整性另行写明。完整推导、非退化条件和引文以各链接正文为准。书面证明与计算辅助证明均未在 Lean 中形式化。

| 编号 | 陈述与范围 | 证据及依赖 |
|---|---|---|
| V.1–2 | 在 $\mathbb Z[\sqrt[3]2]$ 上，整点对应带符号范数的因子对，模范数一单位反向作用唯一。固定非零 $\alpha$ 时的两条线性约束有整解当且仅当伴随元原始，所有解沿其整数倍平移。 | [数域下降](Cubic_Field_Approach.md)，书面，类数一、Smith 子式。 |
| V.3 | $U$ 的有理及整数模型双正则自同构群均为四元群，几何自同构群 24 元，$\bar\kappa=-\infty$。 | [自同构与边界](Integral_Dynamics.md)，Dubouloz 定理及系数比较。 |
| V.4 | 对每个固定 $|n|\ge2$，所有整数 $z$ 纤维合计，输入及纤维 $n$ 倍点输出均整的点对有限。每个非零偶倍要求 $z\mid6$。 | [分母定理](Global_Arithmetic.md)，商映射与有理逼近。未给统一有效高度。 |
| V.5 | 若定义于 $\mathbb Q$ 的占优有理自映射使 $x,y,z,-z-y^2$ 的一个旧量与一个新量代数相关，其全程整数正向轨道互异点有限。 | [基变换分类](Coordinate_Rigidity.md)，II.§3、V.4、复乘和 Riemann–Hurwitz。 |
| V.6 | 在 V.5 中再允许四个明确商函数，甚至允许某个固定正次迭代满足该假设。 | [对角商证明](Quotient_Rigidity.md)，V.5 及常曲线态射刚性。 |
| V.7 | $T^3-2$ 不可约、特征异于 2、3 时，$D\mid 2Q^{3a}-X^3,\ (D,Q)=1$ 等价于三次范数因子及唯一模 $D$ 余式，保留全部重数。 | [范数引理](Generalized_Obstruction.md)，书面。 |
| V.8 | 剩余特征非 2、3 的整多项式模型，$z$ 正次、首项为单位、$3\deg\bar x=2\deg z$ 时，$x$ 不降次。 | [临界引理](Generalized_Obstruction.md)，外侧第一次缩放、奇重根计数。 |
| V.9 | 带 13 进整种子且 $\deg x\le7$ 的非恒定有理多项式解只能为 $(6,4,9)$。有无穷整点的有理定义几何整九次曲线也只余这一型。 | [次数证明](Degree9_Polynomial_Maps.md)，历史 J1、J6，V.7–8 与有限域穷举。 |
| V.10 | 每个固定 $r\in\mathbb Z_{13}^\times$ 有两个整系数正规提升，由 Vieta 互换。每个给定有理 $r$ 的有理候选与整种子问题可终止判定。 | [正规化](Degree9_Polynomial_Maps.md)，V.9、24 个可逆子式、Hensel、零维代数、CRT。 |
| V.11 | V.10 提升满足 $\omega(\partial_T,\partial_r)=1/r$，无有限参数同时令三导数为零。有理正规像满足 $x_5=-r/3,\ y_3=2/9$。 | [曲面二形式](Degree9_Polynomial_Maps.md)，V.10 与 J6。 |
| V.12 | 带有理整种子的双极点十二次候选均满足有理二次分母下的范数余式与一个明确平方条件。 | [二次分母](Degree12_Pell_Curves.md)，IV.9、V.7。 |
| V.13 | 每个固定的正双端阶型 $(a,b,c)$，若 $a<b$，特征零代数闭域上的 Laurent 几何像仅有限条。两个平衡型固定一个端比值也有此结论。 | [变分证明](Degree12_Pell_Curves.md)，正则二形式，含 $(5,6,3)$。 |
| V.14 | 十二次双端 $(4,2,6)$ 在 J6 的支撑及截面假设下满足 $\eta_++\eta_-=0$。 | [局部证明](Degree12_Pell_Curves.md)，Weierstrass 初式。 |
| V.15 | $nH$ 截面仅在尖点交边界，且逐支 $\operatorname{ord}(u,v,w)=(m_i,\ge2m_i,3m_i)$，则 $\sum m_i\eta_i=0$。 | [带重数迹公式](Cusp_Trace.md)，V.14 方法推广，未单独安排复审。 |

[审稿索引](Independent_Audit.md) · [复现入口](Computational_Certificates.md) · 可恢复的后续任务〔原档〕
