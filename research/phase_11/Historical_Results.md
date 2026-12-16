# 历史恢复与证据边界

档案按磁盘版本读取。题目 $z^2+y^2z+x^3=2$，$u=-z,\ v=z+y^2,\ uv=x^3-2,\ u+v=y^2$。固定 x 时乘积不为零，故整点有限。交换两因子与 y 变号保解。标签「旧审」表示旧档有独立复核记录，「旧证」表示已定位证明，「复算」仅用于本期确实重推的内容。旧档总量大，未重新认证全链。

本期核对了 356 个历史文件。公开版的来源散列见[归档对照表](../../data/provenance.csv)。C38 已由 X.104–105 处理。

|阶段与原始入口|核对内容与边界|
|---|---|
|[I](../phase_01/Theorem_Register.md)、[联合复审](../cross_stage/Unified_Theorem_Register.md)|等价变换及固定 x 复算。有理参数 y 的分母 13 不能直接约去。平面、特定二次图及对称 Pell 轨道是不同量词。早期有部分 Lean 记录，Pell 参数曲线的亏格审查只保证有限候选。|
|[II](../phase_02/Proven_Lemmas.md)|普通三次光滑，27 线的 Galois 不变量给有理 Picard 秩 1，去无穷边界后 UFD，泛纤维的有理截面极少。交叉核对 X.1 迹特化与本期几何独审。|
|[III](../phase_03/Nonsymmetric_Sextics.md)、[IV 签核](../phase_04/Mathematical_Signoff.md)|整种子到 13 进良好模型、反变秩、商曲线、二次平方因子、次数 28 证书及局部符号矛盾，见 [IV 主证](../phase_04/Global_Obstruction.md)。旧审及计算辅助。IV.3–4 排除六次无限贡献及固定二次关系，不能只用特殊化的可约性。|
|[V](../phase_05/Degree9_Polynomial_Maps.md)、[VI](../phase_06/Global_Nonic_Obstruction.md)|低次数多项式先限到 (6,4,9)，再用 7、13 进条件及截面排除。旧审及计算辅助。[VI.9](../phase_06/Proven_Lemmas.md) 用 Picard 群和 Bézout 得任意固定总次数不超过三且在 S 上不恒零的关系只给有限整点。没有全体四次关系结论。|
|[VII](../phase_07/All_Multipliers.md)|VII.9 只在保留 z 或 z′ 的倍点与对称中切换，可变倍数、路径任意长，整首尾且含非平凡步时访问点并有限。旧审。|
|[VIII](../phase_08/Four_Fiber_Dynamics.md)|四方向有理输入到整输出的最后一步点对与整终点计数。VIII.12 的 $3/4+\epsilon$ 是非平凡倍点范围，与全体点数不同。旧审。|
|[IX](../phase_09/Integral_Point_Counting.md)|IX.5 给任意固定实 $k\ge1$ 的 $R(x)$ 矩和 $O_k(N)$，不能令 k 任意依 N 增长。IX.11 的奇倍下降另有限定素支撑。旧证与分项审查。|
|[14X](../phase_10/Proven_Lemmas.md)|平方命中的 Fourier 展开、短频与 [高矩细化](../phase_10/Higher_Moment_Refinement.md)。局部容许不等于整解，短频正量仍需抵消控制。|
|[15X](../phase_10_continuation/Proven_Lemmas.md)、[旧审查](../phase_10_continuation/Independent_Audit.md)|已签署至 X.139。详见下文，不把整个索引视为已证。|

## 15X 的关键分支

- X.16 及补论是十二次双端 (4,2,6) 的特定排除。[X.41–48](../phase_10_continuation/proofs/All_Shifted_Z.md) 是任意次数的单极点单根参数排除。X.1 将单值分支转为扭点；X.40–42 用不动点及二进二项式下降；X.43–44 用四次和及 13 进群像；X.45–48 用二、三同源、循环覆盖及局部平方类。本期对照了这些原稿的分支与假设，不宣称重新核验其每个历史输入。X.48 的多项式带种子版本用在 XI.2，有理函数版本只给每条曲线上有限性。
- [X.98–99](../phase_10_continuation/proofs/Local_Growth.md)、X.100–103 的拼接给局部参数和同一有理定义未标记分支。[X.104](../phase_10_continuation/proofs/Label_Fields.md) 的特定标签域含 2 的立方根，阻断该形式边界的有理有界参数。[X.111](../phase_10_continuation/proofs/Single_Integral_Component.md) 是同一分支的各地整系数。X.114–116 可保留固定次数分裂与数域整轨道，[X.116](../phase_10_continuation/proofs/Minimum_Field_of_Values.md) 刻意选出的像上甚至没有小次数仿射点。有理下降仍开放。
- X.64–70 的正奇异级数与扩展主弧没有给余弧下界。X.83–86 在 VQ 与 VI.7 下给 $N^{1/4+\epsilon}$，[X.95](../phase_10_continuation/proofs/Primitive_Six_Terms.md) 单用指定 HA₆ 给 $N^{3/4+\epsilon}$。X.122 的重复素因子不等式保留真闭例外，不能直接用来证明 XI.2。
- X.126–129 排除条件下的高倍及连续两次非平凡倍点。X.130–135 以整数 abc、四项 HA、Siegel 把回整限制到固定有限条曲线，排除 z、z′ 单次二倍。[X.135](../phase_10_continuation/proofs/Primitive_Matching.md) 的原始点配对不含任意同源像。X.136–139 为三进导数与闭盘筛。旧续稿只采纳本期重审部分。新进度见 XI.4–6。
