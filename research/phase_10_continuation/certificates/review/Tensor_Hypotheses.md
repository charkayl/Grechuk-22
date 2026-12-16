# R64　公开四篇外部工作对本项目的适用性

查阅 openai/math 固定版本 0a7d702ba75db81ba09de7600adeefcd637588c1 的主定理、相关定义和形式目标。EffectiveVojta 提供 X.82–86 所需 VQ 的第二个精确陈述接口，前提是采纳对应外部证明。其余三篇在此没有直接替代同一高度输入，也没有把 X.77 的二进参数片下降到 $\mathbb Q$。核验限于外部陈述及它们与本项目的蕴涵。

## 1. Vojta’s conjecture and strong Bombieri–Lang

论文 **Theorem A** 输入固定数域 $K$、光滑固有整簇 $X$、可为空的几何正规交叉约化除子 $D$、大线丛 $A$、固定除位与模型、指定高度的生成截面表达、次数上界 $r\ge1$ 和正有理 $\epsilon$。输出真闭例外集及整数常数，以最小点域 $F=K(x)$ 计
$$
h_{K_X+D}(x)\le d(F)+N_S^{(1)}(D,x)+\epsilon h_A(x)+C .
$$
在正维时可预给整数 $C$，允许另取例外集。算法没有运行时间界。 [Theorem A 与模型、高度约定](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L296)

**形式 EffectiveVojta 的接口可以单独走通。** 精确声明是 1034–1054 行的 coverage、solve_correct、prescribed_correct。coverage 说每个给定的几何 Problem 有有限编码。solve_correct 以存在的偏递归算法对所有正确编码给出 Cut 和正整数 $C$。Cut 指一张图与其上一个多项式，例外为该多项式非消失开集的补，并要求它真闭。Problem.Correct 对最小点域次数有界且避开这一例外及 $D$ 的点给唯一提升、截断计数、判别式与两个指定的截面高度。

- 在项目中取 $K=\mathbb Q,\ r=1$，固定 $W$ 光滑射影几何整，令修改 $Y=W,\ f=\mathrm{id}$，取至少一张非空仿射图。对 $D$ 用约化 Cartier 理想层，SNC 给 étale 局部参数测试，空集给单位理想。$A$ 可取所需 ample 线丛的很充足幂，因而是 big。几何部分的成立不靠编码算法判定。
- 在 635–705 行，Presentation 是线丛写成两个由有限组全局截面生成的线丛的差。以很充足高次扭曲给对数典范丛及 $A$ 的表达。每个 Generator 的截面值用同一纤维基表示，换基只乘共同标量。其绝对高度与经典高度一致，Mathlib 未按次数除的投影对数高度在 250–264 行恰除以坐标生成域次数一次。高度取差与任一通常 Weil 高度只差 $O(1)$。若 $A=L^{\otimes n}$，取足够小的正有理容差 $\epsilon'<\epsilon/n$，很充足射影高度非负，转换回 $L$ 只改变有界项。
- 在 776–793、918–938 行，Contact 可取 ModelContact。把项目固定的 proper model 与边界闭包作为目标。对有理点，DVR 延拓存在唯一，Hit 对应约化命中支撑，坏位不计，其余每个素数至多计 $\log p$ 一次。空边界可取空目标。最小点域为 $\mathbb Q$，故判别式项为零。存在编码后应用 solve_correct，所得真闭集与 $D$ 取并仍真，恰给经典 VQ。
- X.82 使用 SNC 对数模型及好位整点组，截断计数为零。X.84 使用任意固定维数的光滑射影重积对角吹起及空边界，直接适用。X.83 和 X.85 各自的组合、算术证明仍独立，X.86 的四分之一次幂还用 VI.7。每个所选固定几何数据有算法，不自动给整个参数族的统一有效门槛。 [EffectiveVojta 形式几何输入与结论](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveVojta.lean#L949-L1054)

这条接口并非独立的外部重放。MIT 对 EffectiveVojta 明列 lake comparator 一项失败，另有八项通过。导出比较确认三个同名目标，默认及 paranoid 内核重放通过。选用它还需要采纳这项外部证明，证据标准与 X.87 一致。 [MIT Vojta 验证页](https://math.mit.edu/~drew/vojta/#effectivevojta)

论文 **Theorems B、C** 使用几何整射影 log-general-type pair，在 $E(X,D)$ 的补集上分别给低于伪有效阈值的 ample 高度界，以及逐个有限生成域或指定模型的有理点、整截面有限性。该几何例外集与 Theorem A 可算法求出的例外集是不同对象。项目曲面 X.82 的对数紧化有 $K_V+D_V\sim-E$，不满足 log general type。X.84 的亏格一空边界也不满足。B、C 未直接给 X.84 的全族 $B^\epsilon$ 一致计数。 [Theorems B、C 与范围](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L370-L460)

## 2. The abc conjecture 的三类相关输入

- **Effective abc** 对互素正整数 $a+b=c$ 给 $c\le\max\{\operatorname{tow}_6(10^{15}(1+\lceil1/\epsilon\rceil)),\operatorname{rad}(abc)^{1+\epsilon}\}$，有理 $\epsilon>0$ 时可算最小乘数。另一个 **Exceptional ranges** 只界稀疏的高度区间个数，单用它无法确定最后一区间的位置。项目 X.79–81 所用 ABC_Z 是整数乘数不等式，正负号归并到正和式后得到同一接口。形式文件 ClassicalABC 的 abc.variants.lt_constant_mul 和 EffectiveABC 的 explicit_abc_bound 都包含所需形式，后者用自己的 Witt cutoff。MIT 记录这两个挑战均通过全部所列检查。 [整数定理与区间界](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L137) [形式有效 abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveABC.lean#L19-L103) [MIT abc 验证页](https://math.mit.edu/~drew/abc/)
- **Moving binary forms** 固定数域次数上界 $d$、方程次数 $r\ge3$ 及 $\eta>0$，要求平方自由二元型 $F/K$ 和 $P\in\mathbb P^1(K)$ 不在零点。逐位分别把系数向量和点坐标缩为本原，所得一次截断计数满足 $(r-2-\eta)h(P)\le N_K(F,P)+C_{d,r,\eta}(1+h(F)+\delta_K)$。因此固定三标记给数域 abc，有随字段变化的依赖结构。该输入只涉及线和规定的标记，无法直接替代 X.82 的高维小对角不等式。 [Moving binary forms](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L166-L206)
- **Uniform heights on curves** 要求 $C\subset\mathbb P^m_K$ 光滑几何整，按概形由有界数量与次数的非零齐次式 $F_i$ 切出，$D$ 为有限 Galois 稳定几何点集。对 $P\in C(K)\setminus D$，界为
  $$
  \left((2g-2+\#D)/N-\eta\right)h(P)
   \le N_{D,K}(P)+O(1+\textstyle\sum_i h(F_i)+\sum_{Q\in D}h(Q)+\delta_K).
  $$
  $N$ 是曲线的嵌入次数。隐常数只随 $\eta$ 和字段次数、环境维数、嵌入次数、方程数量与次数及标记数的上界变化。空标记时亏格一没有正系数，亏格至少二能控制每个点的高度为方程高度的固定倍数。即使嵌入和方程高度已来自 X.84 的 $O(\log B)$ 预算，逐点高度界也没有给同曲线中点数的 $B^\epsilon$ 界。变化标记又要支付这些标记的高度，截断计数在右侧，不能代替所需的对角排斥。对于奇异平面像还需独立的相对归一化与高度账。 [Uniform heights on curves](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L212-L250)

## 3. Arithmetic tensor geometry 的谱与转移前提

§1 的 **Planar spectral functionals and the two-error bound** 从欧氏平面有限置位的有基有限维复张量出发，同一点的腿可一起操作，限制是在各点分别施加线性映射。对共享指标的乘积 $Y=\bigotimes_\nu D_{I_\nu}(d_\nu)$ 给 $H(Y)=\sum_\nu\Delta(I_\nu)\log_2 d_\nu$，$\Delta$ 是凸包半周长，线段按长度计。它还控制已给定的 $Y=Z+G+L$ 分解。$Z$ 项须逐项落在 $2^{-b}\mathbb Z$，$G$ 项在 $2^q\mathbb Z$，并须满足 $\log_2(1+3\|L\|_F/\|Y\|_F)+b/(b+q)<1$。推论对张量幂和次指数个受限线网才得每拷贝代价下界。在两个距离一的点，单矩阵的函数值就是对数秩。 [几何定义、定理和推论](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L165-L288)

后段的 **Polynomial certificate** 要给整数多项式张量，对每个复参数赋值都控制谱上确界，另有次数、系数及赋值大小控制。**Transfer through a finite prime** 禁止同时出现向指定复目标的极强逼近、满足规模关系和总地方权重的超高 $p$-进逼近，以及每个复嵌入上大测度诸页均有统一低谱证书的序列。X.77 的隐函数分支只给一个二进斑块中的代数点和局部秩。若要用转移定理，尚缺置位目标、误差分解、各嵌入上的统一证书及一个将谱隙解释成曲面点数或下降的映射。目前没有从 X.77、X.82 的同余或矩阵直接推出新的谱结论。 [多项式证书](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5693-L5713) [有限位转移](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240)

## 4. Adelic comparison for tensors and Hodge filtrations 与 X.77

**Adelic comparison theorem for tensors** 先给定一个全虚数域 $K$ 和其所有地方的权重 $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$。对同一非零置位 $K$-张量 $T$，Archimedean 的 $F_v$ 是系数 Euclidean 范数，有限处是系数最大范数。对各 $\lambda>0$，定理给同一个几何 $H$ 及各地方函数的概率律，满足 $P_v(T)\le H(T)+\lambda\log F_v(T)$ 和 $\sum_v n_v(\mathbb E P_v(T)-H(T))\ge0$，从而控制总期望差距。它比较已给定的全局对象。对标量 $c$ 有 $H(c)=0,\ P_v(c)=\lambda\log|c|_v$，回到积公式。若把 X.77 的代数系数放入 $L(i)$，仍可用定理，但该扩域及观察一个二进位无法证明它们属于 $\mathbb Q$。单个矩阵的全局秩也只说明消元非奇异。 [域、范数和比较定理](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L305-L443)

例子是 $U^2=17$ 与九个自由参数的直积。$17\equiv1\bmod8$，在 $\mathbb Q_2$ 有两条光滑分支，每条能选任意九个有理自由参数，得到的 $U$ 仍都非有理。在 $\mathbb Q(\sqrt{17},i)$ 中它仍满足同一标量积公式。此例区分局部可解、代数点和有理下降。

后段 **Arithmetic transport** 另需穿孔直线上的极化积分、权零 Hodge 变分及配套有限层。测试是与惯性可交换并随嵌入搬运的 dyadic 模自同构。给定两组复嵌入概率均 $\ge\delta$，须有 $1+\log k+h_b+A=o(\delta S)$。结论是在每个尺度从两组各挑一个嵌入及相位、网格等，使固定有界测试表中归一化位移的超滤极限相同，并保留条件熵下界。X.77 没有这些变分、测试和嵌入包，也没有任何从相同极限到所有 Galois 共轭系数相等的步骤，因而此结论同样不提供全局下降。 [Arithmetic transport 的规模、惯性和两包条件](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13875-L13974)
