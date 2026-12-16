# 截断 Vojta 的精确输入

以下 VQ 是本期的**外部条件**。对 $\mathbb Q$ 上光滑射影几何整簇 Y、约化简单正规交叉除子 D、充足线丛 A 和正有理 $\epsilon$，在一个固定真闭集（含边界）外，所有有理点满足
$$
 h_{K_Y+D}(P)\le N_D^{(1)}(P)+\epsilon h_A(P)+O(1).
$$
固定模型除去有限多个坏素数，每个约化碰到 D 支撑的素数只计一次 $\log p$。不同分量的交不能重复计数。本文使用普通绝对对数 Weil 高度。省去有限个位仅改变常数。

[预印本定理 A，L253–287](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L253) 的 $K=\mathbb Q$、次数一、几何整射影情形给此形式，判别式项为零。对照 [TruncatedVojta.lean L282–292](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/TruncatedVojta.lean#L282) 中的 truncated_height_inequality，取有理定义域和 r=1，充足丛是大丛，所需的是全局 Weil 高度及相应模型。另一接口是 [EffectiveVojta.lean](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveVojta.lean#L1004) 的 Correct、Solved、coverage、solve_correct。取恒等修改，有限仿射图，典范丛与误差丛各写成两个全局生成丛的差，截面高度用有理齐次坐标本原化，ModelContact 在良位检测约化。详见 [X.92](../phase_10_continuation/proofs/Effective_Interface.md)，其外部版本较早，12 月 14 日比较目标修订见 [审计](agent_lit/audit.md)。本期逐项对照了新版本 Correct、Solved 的量词，没有完成独立的 Lean 语义等价证明。两条接口来自同一外部工程。

- [XI.1](proofs/Fibre.md) 用固定维数三的乘积。二点截断计数一次，净余量分别为 $1/2,1/3,2/3$ 倍的底高度。例外闭集仍可能含有支配底的曲面。利用同一纤维点集的笛卡尔平方即可得到点态一致界。
- [XI.2](proofs/Moving_Centre.md) 改成一个点和一个有理中心，加入对角，完整处理例外面及曲线。一次坐标纤维退化时用固定常数和 X.48。
- [XI.3](proofs/Polynomial.md) 只为避免借用更强的数域输入而额外使用较高维的固定参数空间。每给定 D，归纳只调用有限个固定簇。
- 三项都不使用强 Bombieri–Lang 的一般型推论。VQ 对原曲面的直接代入由 [几何文件](Geometry_of_the_Surface.md) 解释。论文所声称的算法不等于本项目已运行并找出了例外多项式或高度截止。

**与回整计数的兼容性。** 若采用 VQ，则也能供给 X.130 所需的整数 abc 和四项 HA 的有理数特例。前者取三标记直线，后者在四坐标和为零的射影平面上取四条坐标线，任三条无公共点，故 $K+D\sim H$。本原化后截断项恰计四项赋值不全相等的素数（允许丢失固定有限位）；取误差 $\epsilon$ 后斜率为 $1/(1-\epsilon)$，可任意接近一。非零齐次式可取为在真闭例外上消失而在该平面上不恒零的式子。这里不推断例外为空。反过来 XI.5–6 的算术应用本身不需假定所有维数的 VQ。
