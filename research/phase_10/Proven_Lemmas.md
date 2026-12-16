# 第十阶段定理登记

每项以链接的定理正文及其中的假设为准。B 指覆盖广泛区域的计数或结构性改进，C 指辅助结果。X.5 仅登记无条件的逻辑蕴含。没有原题的 S 级证明、A 级全局有效归约或 Lean 验证。新编号指本项目首次登记，不主张文献首创权。

|编号|精确范围与结论|依据与证据|
|---|---|---|
|X.1 · B|固定 $0<\delta<\lambda=(3-\sqrt3)/6$，三次根乘 $q^{-1}$ 的未归一化区间误差按 $d\le B,(d,q)=1$ 的绝对值和 $\ll_\delta B(\log B)^{-\delta}$，一致于共同 $q$。|[证明](Square_Value_Distribution.md)，Shiu、CRT、素理想 Mertens|
|X.2 · B|全部 $\vert x\vert \le N,\min(\vert u\vert ,\vert v\vert )\le N(\log N)^\theta$ 的整点 $\ll_\epsilon N(\log N)^{-(\lambda-\theta)/3+\epsilon}$，一致于 $0\le\theta\le\lambda$。节省须指数为负。|[证明](Square_Value_Distribution.md)，X.1 与实际分配的二阶展开|
|X.3 · C|固定 $0<\theta,\eta,\ \theta+\eta<\lambda$，指定正因子盒中所有约分分母整除 $Q$ 的频率合计为 $(\log N)^{\theta/2+o(1)}$，全体频率才精确计真点。|[证明](Integral_Point_Lower_Bounds.md)，IX.8、X.1|
|X.4 · C|固定底数每处可另选局部点，当且仅当 $x\not\equiv3\bmod4,\ x\not\equiv4\bmod5$。X.2 子计数的任意固定 $k\ge1$ 阶矩有同一对数节省，任意小指数损失。|[证明](Higher_Moment_Refinement.md)，后者需要 IX.5|
|X.5 · 条件|若所列 $K_y=16(y^4+8)$ 的仿射 Mordell 整点平均数有界，则全体的各固定矩、$A,M$ 有 $\lambda/5-\epsilon$ 的对数节省。H6 足以推出该前提。|[推导](Higher_Moment_Refinement.md)，X.2、IX.5。H 未证|
|X.6 · B|从有限整数投影种子出发，允许任意整数剪切、任意有限块长、中间态不要求平方。可达根类顶点的 $\sum \vert d\vert ^{-\sigma}<\infty$，任一固定 $\sigma>1/3$。|[图与证明](Block_Return_Dynamics.md)|
|X.7 · B|上述全部分量中不同真整点终点 $\vert x\vert \le N$ 的数量 $\ll_\epsilon N^{(\alpha+1/3)/(2\alpha+1)+\epsilon}$，$\alpha=0.9582$，常数依赖种子。|[证明](Block_Return_Dynamics.md)，X.6、较大筛、三下降与三扭|
|X.8 · C|IX.12 的非扭奇倍到非整后固定 $t$ 偶倍回整，$p^a\parallel m,\ p>3,\ c_p=1$ 时 $p^a d_p\mid E$，所有此类 $p^a$ 之积整除 $E$。|[证明](Unbounded_Odd_Multiplication.md)，IX.12–14、LTE|
|X.9 · B|同一两步路径只截起点 $\vert x\vert \le N$，含两倍数标签总数至多 $\exp(O(\sqrt{\log N/\log\log N}))$。若 $m$ 的 Wieferich 支撑预先固定则 $\ll_\epsilon(\log N)^{1+\epsilon}$。|[证明](Unbounded_Odd_Multiplication.md)，X.8、VIII.3、IX.13–14|
|X.10 · C|IX.16 的指定非对称双端 $(4,2,6)$ 亏格零模型，有有理点，若 $y$ 几何二次复合，则次数至多二的数域上存在满足式 (9) 的三次图。|[证明](Degree12_Continuation.md)，椭圆加法的迹|
|X.11 · C|式 (9) 的三次式在任意 13 进位系数整，首项系数为单位，九次式约化至多一个几何奇重根。|[证明](Degree12_Continuation.md)，逐盘 Gauss 范数|
|X.12 · B|所有次数至多二的数域上任一三次 $f$，$T^4+8-4f^3$ 有至少三个不同有限几何奇重根。X.10 的四次投影必本原，单值群为 $A_4$ 或 $S_4$，有限分歧只有三种重数分布。|[计算辅助证明](Quartic_Monodromy.md)，X.10–11、两套全域算法|
|X.13 · C|同一分配 $u=1$ 在全部乘积素数和 $p\le c\log N,\ 0<c<1$ 处真局部可开平方但非整平方，底数至少 $N^{1-o(1)}$ 个。另有间距一序列。|[证明](Independent_Arithmetic_Approaches.md)，CRT 与高斯整数|
|X.14 · C|X.3 盒内有 $N(\log N)^{o(1)}$ 个不同投影分量的互近边，和非平方且在所有 $p\le T$ 处为局部平方，不要求大乘积素数。|[证明](Independent_Arithmetic_Approaches.md)，[删点](Nonperiodic_Constructions.md)，X.2–3、6|
|X.15 · C|固定 $a,c,\sigma>0,\ 7a+4c+3\sigma<1/2$，至少 $N^{1-2a-c-\sigma-o(1)}$ 个不同底数有 $u=p^2$ 的指定互素分配，过全部乘积素位和小辅助素位，开方距离在 $[N^{-\sigma}/2,N^{-\sigma}]$，仍非整平方。|[证明](Square_Gap.md)，X.14 的局部选择、二阶导数法|
|X.16 · C|IX.12 路径的有符号四次幂自由部分与根基满足 (14)，$p>3,\ 4\nmid v_p(m^2+e)$ 的素数乘积 $\gg(\log X)^{1/864}$。|[证明](Cubic_Field_Descent.md)，IX.8、14、X.9、外部高度界。$229/300$ 使用 IX.23|
|X.17 · C|每个正整数 $w$，三角权 $K(w)$ 与整平方指示的差在 $[0,4/w]$。|[证明](Short_Frequencies.md)，几何级数与整数相位|
|X.18 · B|负底数盒 $\mathcal D_N$ 有 $\gg N$ 个不同底数，零频项 $\gg N^{1/642}$，全频与实际平方计数差 $O_\epsilon(N^{-1+2/321+\epsilon})$。|[证明](Short_Frequencies.md)，Irving 引理 2.3 及权界、X.17|
|X.19 · B|全体有序因子分配中 $w>0$ 的 $K(w)^2$ 与整平方指示之差绝对可和。相应二进壳非负级数发散等价于原题无穷，是否发散未判。|[证明](Full_Spectrum.md)，X.17、X.7 三下降。零频下界另需 X.18|

## 依赖与审查入口

[独立审查表](Independent_Audit.md) 标明各项是单审、复审还是另有计算步骤。X.1、X.2、X.6、X.7、X.17、X.19 的可和性不依赖 IX.5 的固定矩定理。有限枚举和浮点诊断不计入上述解析证明。
