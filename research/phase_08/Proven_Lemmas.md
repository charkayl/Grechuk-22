# 第八阶段定理登记

所有输入输出均指原仿射图有定义，曲面方程为 $x^3+y^2z+z^2=2$。倍数 $n$ 非零，非平凡指 $\lvert n\rvert\ge2$，即使扭点上作用等同于对称也按倍数绝对值计。$x$ 操作允许附加二扭。不计重复路径或重复倍数标签。计数中的 $\epsilon>0$ 任意，$N\ge2$，$m\ge3$ 为固定整数。完整假设和逐项证明以链接正文为准。

|编号|精确结论与范围|证明及依赖|
|---|---|---|
|VIII.1|任一 2 进整输入，固定 $x$ 的非零偶倍及其二扭平移均不在整仿射图内。|[二倍与形式群](X_Fiber_Even_Multiplication.md)|
|VIII.2|固定无重根整多项式次数至少三，给定素集外取值的赋值皆偶，非零值的整数自变量个数至多随素集大小指数增长。固定 $x,y$ 倍点商值各有 $O_\epsilon(H^\epsilon)$ 个整输入。|[平方类、单位方程](Counting_Theorem.md)|
|VIII.3|四阶、六阶固定商给规范高度比较与统一实处估计，输入次数分别至多 4、6，非扭有统一正下界。|[复乘线性形式及次数](Counting_Theorem.md)|
|VIII.4|固定倍点的齐次式计数，次数 $l>2e$ 时非零值至多 $X$ 的本原方向有 $O_J(X^{2/l})$ 个，$e$ 为允许闭区间上重数上界。|[分壳与 Roth](Counting_Theorem.md)|
|VIII.5 · B|跨所有绝对值至少 $m$ 的整数倍，分别按固定 $x,y$ 的大小不超过 $N$ 计整到整点对，指数为 $3/m^2+\epsilon,\ 8/m^2+\epsilon$。|[VIII.2–4](Counting_Theorem.md)|
|VIII.6|固定 $y$ 上，整输入二倍整当且仅当 $2z+y^2\mid3x^2$，必 $y$ 奇。|[切线](Y_Fiber_Arithmetic.md)|
|VIII.7|长度 $B$ 区间，$0<\lvert y\rvert\le N,\ y^4=f(s)$，固定次数上界及固定分母，非平方情形点数 $O_\epsilon(B^{1/4}N^\epsilon)$。|[行列式证明](Y_Fiber_Arithmetic.md)|
|VIII.8 · B|按 $\lvert y\rvert\le N$ 计全部非平凡 $y$ 整倍点对，并集 $O_\epsilon(N^{32/33+\epsilon})$。|[VIII.5–7](Y_Fiber_Arithmetic.md)|
|VIII.9|整输出迫使 $x,y$ 步输入整，$z,z'$ 步输入的横坐标 $x$ 整。后两种若为二倍则 $t=L^2$ 或 $-2L^2$，若输入也整则 $L=1$。|[最后一步](Four_Fiber_Dynamics.md)|
|VIII.10|三个 $j=0$ 纤维的有理输入二倍到整输出，按 $\lvert x_{\rm out}\rvert\le N$ 计无标签点对 $O_\epsilon(N^{3/4+\epsilon})$。|[VIII.7、9 和乘积式](Four_Fiber_Dynamics.md)|
|VIII.11|同三纤维的绝对值至少 $m$ 倍，整输出横坐标界下指数 $6/m^2+\epsilon$。|[立方类与零点重数](Four_Fiber_Dynamics.md)|
|VIII.12 · B|四类全部有理前驱到整点的一步点对，以及任意长混合路径的不同整终点，同一横坐标界下指数 $3/4+\epsilon$。最后非平凡步绝对值至少 $m$ 时指数 $6/m^2+\epsilon$。|[VIII.1、5、9–11](Four_Fiber_Dynamics.md)|
|VIII.13|十二次双端 $(4,2,6)$ 有无穷整点时满足 $b^2+Ab+B+Ck=0,\ C$ 常数，若 $b$ 至多二阶则 $C=0$。|[四张分支与迹](Degree12_Zero_Trace.md)|
|VIII.14|上行 Vieta 保像时商参数 $x,y$ 是四次、二次多项式，判别式恰两奇根，二者生成商域。|[二重覆盖](Degree12_Zero_Trace.md)|
|VIII.15 · B|判别式前后奇根数相等、剩余特征大于三，$3\deg X>4\deg Y,\deg Y>0$ 且 $Y$ 首项为单位则 $X$ 首项也为单位。|[外盘与临界半径](Cross_Degree_Theory.md)|
|VIII.16 · B|剩余域为模 13 素域，保奇根数且 $Y$ 次数仅损一，原与约化均严格 $X^3$ 次数占优时，$X$ 不能损失一至四次。|[VIII.15、17](Cross_Degree_Theory.md)，计算辅助|
|VIII.17|模 13 的四次、二次次数箱，至多两奇根且至少一坐标非常数时仅五类，满次有五双根、二单根和反射对称。|[两套规范与完整表](Degree12_Conic_Exclusion.md)，计算辅助|
|VIII.18|具局部整种子的四次、二次多项式对，判别式至多两奇根时必同中心偶对称。排除 Vieta 对称 $(4,2,6)$ 无穷整点像及整个低极阶分支。|[VIII.13–17](Degree12_Conic_Exclusion.md)，计算辅助|
|VIII.19|固定 $x$，奇倍横坐标比 $(r/d)^2$ 约分后，整输出等价于 $(rd)^2\mid\gcd(u,v)$。|[平方类与局部参数](X_Fiber_Odd_Multiplication.md)|
|VIII.20 · B|非扭整到整奇倍步 $H(u/v)\ll\lvert A\rvert^{1/10},\ g\gg\lvert A\rvert^{2/5},\ \operatorname{rad}\lvert A\rvert\ll\lvert A\rvert^{9/20}$。|[VIII.3–4 及二次范数](X_Fiber_Odd_Multiplication.md)|
|VIII.21|单极点 Vieta 保像的十二次有理定义几何整曲线只有有限整点。|[首项抵消与模 13](Degree12_Remaining_Types.md)，计算辅助|
|VIII.22|两个指定点及其对称像在四纤维上没有任何非平凡倍点有理前驱。|[明示高度与穷尽](Integral_Descent.md)，计算辅助|
|VIII.23|跨因子平方检验的正差商严格下降，累计 $\sum n_i^3t_i^2\le4 y_0^2$。|[直接配方](Integral_Orbit_Candidates.md)|
|VIII.24|四纤维混合整首尾路径在 2、3 和 2 非立方素数处全程整，绝无 $x$ 偶倍。|[VII.1 和 VIII.1、9](Unified_Local_States.md)|
|VIII.25|两个模 11 反例否定直接扩展 VII.3 的局部归纳。|[有理数群律和良约化](Unified_Local_States.md)|
|VIII.26 · B|四类整到整单步，按输入 $\lvert x\rvert\le N$ 计，全部非平凡倍点对指数 $8/11+\epsilon$。|[VII.9、VIII.5–8](Global_Height_Absorption.md)|
|VIII.27|任意给定整目标，四纤维一步的全部有理原像及合法倍数集合可有效判定。|[VIII.9、22，显式高度迭代](Global_Integral_Points.md)|

表中 B 标注为主要覆盖范围。其余为辅助定理或具体分支。全部均未经 Lean 核验。[独立审查](Independent_Audit.md) 标明复核范围。VIII.20 的 abc 推论单列为条件性推论，不在无条件登记之中。
