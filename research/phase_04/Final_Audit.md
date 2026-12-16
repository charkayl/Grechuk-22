# 第四阶段定稿与复核索引

2026 年 12 月 10 日。目标方程为 $z^2+y^2z+x^3=2$。本轮达到项目 **A 级**，有计算辅助的六次曲线排除证明。原方程的整数解有限性或无限性仍未判定。

**主结论。** 对在 $\mathbb Q$ 上定义的每条几何整射影六次曲线 $C_6$ 包含于该三次曲面的情形，曲线在给定仿射图只有有限多个整点。因此不存在像为六次曲线的 Pell 无穷整数轨道。再由既有的平面截面定理、Picard 群和 Bézout 定理可知，任意单个固定非零 $q\in\mathbb Q[x,y,z]$ 且 $\deg q\le 2$ 都只能留下有限整点。后一个量词允许任意三坐标混合，但没有给出对所有 $q$ 的统一点数界。

## 最短证明链

| 步骤 | 需要的事实 | 复核位置 |
| --- | --- | --- |
| 1 | 无穷整点迫使归一化有两处共轭的满三阶极点，六次像在 $y\mapsto-y$ 下稳定 | [历史依赖和审稿](Symmetry_Independent_Audit.md) · [30 个代表与提升](Finite_Field_Verification.md) |
| 2 | 商三次的奇点给出 $H=h^3,K=hk,W=K^2,C=-s/(8K(H-2))$ 和平方因子。退化切片分开处理 | [III.4 及参数转换](../phase_03/Genus_Zero_Sections.md) · [特殊切片、差商与判别式](../pell_audit/Algebra.md) |
| 3 | $M=U=E=E_W=0$ 对所有允许的平方因子见证都必要 | **[IV.8 四余式证明](Incidence_Projection.md)** · [次数 28 的有限域见证](Degree_28_Witness.md) · [补充审稿](Incidence_Review.md) |
| 4 | $L=HC$ 在 2 和 3 的单位部分由任意一个光滑整种子决定 | [III.15 和 III.16](../phase_03/Genus_Zero_Sections.md) · [重算范围](Symmetry_Independent_Audit.md) |
| 5 | $p\equiv5,7\bmod12$ 时 $v_p(L)$ 为偶，包括 $p=53,317$。合并 2、3 的限制产生模 12 矛盾 | **[IV.1–IV.3 算术证明](Global_Obstruction.md)** · [原式直接复算](Computational_Certificates.md) |
| 6 | 排除全部固定二次关系，确定更高次数曲线的下限 | [IV.4 及九次规范形](Alternative_Constructions.md) |

第 3 步有两条证明。原 [III.13](../phase_03/High_Genus_Rational_Points.md) 处理光滑覆盖的有理点。新证明只取主定理所需的投影等式，用维数和有限纤维将泛点关系延拓到所有特化。这样可以从主证明中删去 914 次判别式的分解、特殊临界值唯一性、两个特征零数域的特化以及对光滑覆盖有理点的枚举要求。新证明仍使用历史的精确判别式恒等式及差商公式。III.15–16 关于整性的论证保留。未重复历史 J1 的大枚举，未重做全部大结式，未取得全链 Lean 验证或外部同行评审。

## 补充工作包 本阶段

在首轮三个并行工作包结束后，主代理提出四余式证明。Sol High 专门审查几何点量词、余维二特化与有理分支。Luna Low 计算代理独立核对两个 28 次有限域多项式、一次公因式及其根。输入限于历史差商与 III.13、标准 $M,U,E$ 系数和小证书。验收条件为取得一个完整见证、两套程序给出相同的 28 个系数并分别验证次数，或明确提出反例后停止。两人均在独立目录交付。主代理核对脚本时发现第一份计算草稿有多项式相加漏项及余式除法取逆对象错误，计算代理在正式版修正并加了两个边界断言。早期草稿未用作证明。两套正式程序均通过。

## 离线复核

在本目录用 Python 3.12 标准库运行，保留断言。

~~~powershell
python -B certificates/recheck_all.py
~~~

统一入口〔原档〕 · 原始输出〔原档〕 · 模 17 证书与两个实现〔原档〕 · [主证书清单](Computational_Certificates.md)。该入口从已保存的 C# 枚举输出重新计算秩。若要重新编译并枚举，可另运行主证书页的重建命令。独立审稿末尾的同目录文件在交付版位于 [审稿脚本](certificates/review/verify_iv.py) 和 [报告输出](certificates/review/verify_iv_raw.txt)。

[第一批定理 IV.1–7](Proven_Lemmas.md) · [补充定理 IV.8](Incidence_Projection.md) · [文献](Literature.md) · 下一步〔原档〕。对原问题仍须考虑单极点九次及以上曲线、双极点十二次及以上曲线，以及整点在曲面上 Zariski 稠密的可能。
