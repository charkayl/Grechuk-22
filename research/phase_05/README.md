> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Project Grechuk 22　Phase V · Beyond Sextics

2026-12-12 启动，12 月 14 日接续。研究对象为
$$
 z^2+y^2z+x^3=2,\qquad (x,y,z)\in\mathbb Z^3.
$$

**原方程的整点有限性仍未判定。第五阶段自评 B 级。** 判定全部射影九次曲线所需的最后一个次数型仍然开放。第四阶段的六次结论按原有计算辅助证明状态继承。

## 主要进展

1. **跨所有底数的有限性。** 对每个固定 $|n|\ge2$，在所有 $z$ 纤维中合计，输入及 $n$ 倍点输出同时为整数的点对有限。非零偶倍还强迫 $z\mid6$。[证明](Global_Arithmetic.md)
2. **八个有理函数给出递推筛选条件。** 对任一占优有理自映射，只要某次正迭代使指定八函数中一个旧值与一个新值在函数域上代数相关，就不能产生全程为整点的无穷互异轨道。八函数含三个原坐标、Vieta 伴随坐标及四个椭圆曲线商函数。[坐标分类](Coordinate_Rigidity.md) · [扩展定理](Quotient_Rigidity.md)
3. **九次只余 $(6,4,9)$。** 每个固定的 13 进单位 $r$ 恰有两个正规整系数提升，互由 Vieta 对合给出。对每个指定的有理 $r$，是否存在有理候选和整种子可终止判定；有理参数无界问题仍在。[主证明](Degree9_Polynomial_Maps.md)
4. **十二次双极点。** $(5,6,3)$ 的几何像只有有限条。对 $(4,2,6)$ 证明了首项的零迹及二次域限制。另有任意阶的有限像与尖点迹判据。[Laurent 证明](Degree12_Pell_Curves.md) · [任意阶](Cusp_Trace.md)

## 导航

-  · [定理登记](Proven_Lemmas.md) · 下一轮的三个具体任务〔原档〕
- [三次域下降](Cubic_Field_Approach.md) · [双正则自同构与对数曲面](Integral_Dynamics.md) · [范数余式与临界降次](Generalized_Obstruction.md)
- [独立审查与程序勘误](Independent_Audit.md) · [计算证书与复现](Computational_Certificates.md) · [失败路线及边界](Failed_Approaches.md)
- [来源](Literature.md)

## 核验

已有全流程复跑，见输出〔原档〕。再次复现可在本目录运行以下命令。

~~~powershell
python -B check_archive.py
python -B replay.py --full
~~~

没有进行新的 Lean 形式化或外部同行评审。程序包保留错误旧件用于溯源，验收入口只运行修复后程序与独立程序。
