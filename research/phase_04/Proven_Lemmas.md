# 定理登记及依赖

记 $S$ 的仿射部分为 $U_0:z^2+y^2z+x^3-2=0$。归一化有理原像是整种子的条件，任一条几何整曲线若有无穷整点，则有光滑整种子。参数 $L=HC$ 与旧种子多项式 $L(t)$ 的含义不同。

| 编号 | 假设和结论 | 证明位置及状态 |
| --- | --- | --- |
| IV.1 | $p\ge5,(3/p)=-1$，在 $\mathbb Q_p$ 上 $H=h^3,\ hC(H-2)\ne0,\ M=E=E_W=0$。则 $v_p(HC)$ 偶，且 $v_p(h)=0$ 时 $v_p(C)=0$。 | [算术证明](Global_Obstruction.md) 和全支撑线、结式、有限域证书。允许任意有理局部临界值 $W$。 |
| IV.2 | 对满足 IV.1 所用代数式的有理参数，另外要求 $v_2(L)=-5,\ 32L\equiv3\bmod4,\ e=v_3(L)$ 奇，$3^{-e}L\equiv1\bmod3$。则参数集为空。 | [模 12 矛盾](Global_Obstruction.md)。这里把 III.15 的已知精度弱化为所需精度。 |
| IV.3 | 任一在 $\mathbb Q$ 上定义、几何整、射影次数六的曲线 $C_6\subset S$，其仿射整点有限。因而不存在这样的六次 Pell 像上的无穷整数轨道。 | J2、III.1–2、III.4、第一阶段碰撞消元、III.13、III.15–16 与 IV.1–2。计算辅助证明。 |
| IV.4 | 对每个固定非零总次数至多二的有理多项式 $q(x,y,z)$，$U_0(\mathbb Z)\cap\{q=0\}$ 有限。 | [Bézout、Picard 群及 IV.3](Alternative_Constructions.md)。可约或非约化截面均在范围内。 |
| IV.5 | 在 III.13 的几何整覆盖和既有 Newton 边数据下，$H$ 在 $X,Y,X',Z$ 的极点各有六个有理 Galois 轨道。 | [剩余域证明](Effective_Runge.md)，两项剩余范数经独立核对。 |
| IV.6 | 在同一参数覆盖的有理无穷远点附近，每个素数 $p$ 均存在局部参数点使 $v_p(h)=v_p(-128/9)-2n$，其中 $n$ 任意充分大。 | [有理局部参数与逆函数定理](Denominator_Restrictions.md)。限于局部参数曲线。 |
| IV.7 | 对有理多项式解的次数型 $(7,9,3)$，经有理平移必有 $z=\lambda P,x=r+Pq$，其中 $P,r$ 由三次域两个有理坐标确定，$q$ 为四次。另有域中平方及范数必要条件。 | [显式代入](Alternative_Constructions.md)。对本次数型的存在性仍待判定。 |

## 上游输入

- [跨阶段 J2–J4 的证明](../cross_stage/Mathematical_Relationships.md) 和 [统一登记](../cross_stage/Unified_Theorem_Register.md) 给出 Picard 群、单边界排除、双极点和规范二次式。J4 的四次判别式用于核对几何，IV.3 无须把它当成充分判据。
- [第三阶段非对称定理](../phase_03/Nonsymmetric_Sextics.md) 使用有限域几何、正则模型、30 个代表及反变方向唯一提升。III.3 的三重点与 118 个种子类是旁支。
- [商三次及二进、三进推导](../phase_03/Genus_Zero_Sections.md) · [第一阶段规范消元](../phase_01/PellCritical.md) · [独立代数审计](../pell_audit/Algebra.md) · [III.13 的临界值覆盖](../phase_03/High_Genus_Rational_Points.md)。III.13 将第二投影 $U(K^2,H)=0$ 作为所有成功候选的必要条件，供 III.15–16 使用。
- $v_2(h)=-3,\ v_3(h)\ge1,\ D\equiv21\bmod36,\ |x|>33880$ 是原候选的先前必要条件。IV.3 无需 III.17 的整数种子搜索，也无需 Faltings 的非有效上界。III.5 的单位迭代仍是正确的条件命题。
- 新论证有整数和有限域程序证书，未作完整 Lean 形式化。独立审查的重跑范围见 [审查报告](Symmetry_Independent_Audit.md)。
