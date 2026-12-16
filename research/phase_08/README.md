> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Project Grechuk 22 · Phase VIII
## 全局算术刚性　2026-12-14

$$
 S:\quad z^2+y^2z+x^3=2,\qquad z'=-z-y^2 .
$$

**本轮评级 B。原方程整数解的有限性仍未判定。** 本轮获得四纤维末步的统一计数、固定目标的有理前驱算法、跨次数的极阶约束和十二次若干分支的排除。没有证明全部混合回整路径的有理点并集有限，未完成十二次分类。

## 核心结果

**整终点。** 允许有理起点、任意长度的有限路径、四类纤维任意非零整数倍、$x$ 上的二扭平移及基本对称，每步必须在仿射图有定义，至少一次倍数绝对值不小于二。若只计 $|x|\le N$ 的不同整终点，则
$$
 \#\text{终点}\ll_\epsilon N^{3/4+\epsilon}.
$$
若最后一次非平凡倍数的绝对值至少为固定 $m\ge3$，可改为 $O_{m,\epsilon}(N^{6/m^2+\epsilon})$。证明直接计数任意有理前驱到整点的单步点对，允许任意中间分母。见 [VIII.9–12](Four_Fiber_Dynamics.md)。

**奇偶倍。** [固定 $x$ 的非零偶倍全部被排除](X_Fiber_Even_Multiplication.md)，即使附加二扭也不行。在整首尾的混合路径中也不能出现这种操作。奇倍有[精确整除判据及根基界](X_Fiber_Odd_Multiplication.md)，合格整输入按 $|x|\le N$ 计至多 $O_\epsilon(N^{1/3+\epsilon})$。固定 $y$ 的全部非平凡整倍点对按 $|y|\le N$ 计至多 [$O_\epsilon(N^{32/33+\epsilon})$](Y_Fiber_Arithmetic.md)。两种计数的高度不同。

**原始点。** [原始点证明](Integral_Descent.md) 表明 $(8,7,-15)$、$(301,330,-108649)$ 均不能从任何含非平凡倍点的合法路径到达。[一般判定算法](Global_Integral_Points.md) 可逐目标求全体有理前驱及倍数条件。

**十二次。** [低极阶迫使 Vieta 对称](Degree12_Zero_Trace.md)，[模 13 及提升](Degree12_Conic_Exclusion.md) 排除双端 $(4,2,6)$ 的整个 Vieta 对称分支。另排除[十二次单端的 Vieta 对称情形](Degree12_Remaining_Types.md)。[外根定理](Cross_Degree_Theory.md) 适用无次数上限，要求判别式奇根数保持。剩余的非对称像和其他类型仍须处理。

## 使用档案

- 从和[27 条编号记录](Proven_Lemmas.md)进入相应证明。
- [审计范围](Independent_Audit.md)、[失败路线](Failed_Approaches.md)、[文献](Literature.md)分别说明证据边界。
- [全部程序与数据入口](Computational_Certificates.md)及重跑记录〔原档〕可在本地核对。完整重算使用临时副本，历史阶段只读。
- 下一轮的精确任务〔原档〕优先研究有理前驱树、奇倍相关整除及非对称四次投影。

数学证明和计算辅助证明尚无 Lean 核验，所称审查为本项目内部独立模型审查。新结论指本项目中的推进。
