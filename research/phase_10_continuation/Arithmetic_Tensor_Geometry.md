# 算术张量几何与 Grechuk 22

**研究快照为 2026 年 12 月 15 日。** 本页区分作者的论文主张、第三方对特定形式陈述的核验、项目对陈述的人工语义核对、项目自证的数学推论。结论分支见各节。没有从四篇新论文得到原曲面的有限性或无限性。

## 版本和核验范围

核查 [官方仓库](https://github.com/openai/math) 时采用 [0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1)。四个预印本目录在 [12 月 12 日 16:59 UTC 的提交](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c) 中加入。目录名、手稿日期和公开提交日期应分开。L27 在各路径的提交史中未见更新，核查范围仅及当时公开且可访问的版本。见 L27 清单和四份 PDF 链接〔原档〕、逐件散列〔原档〕 和 [R64 的独立假设核对](certificates/review/Tensor_Hypotheses.md)。主研究使用同一提交的 TeX 正文及 Lean 目标文件，逐一核过所用章节。没有执行任一论文仓库中的外来程序。

| 原论文及定位 | 项目需要的量词 | 证据状态 |
|---|---|---|
| [Arithmetic tensor geometry，§1 两种误差](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L165-L288) | 平面上置位张量、共享指标的乘积、逐项二进格和整除误差、Frobenius 小误差 | 作者主张。官方 [382 范围第 18 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L18) 明言一般张量界未纳入 Comparator。 |
| [Adelic comparison for tensors and Hodge filtrations，A.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L305-L443) | 同一个全虚数域上的非零张量、所有地方的带权比较。Hodge 部分另有变分假设 | 作者主张。一般张量及 Hodge 比较均未由上述目标完整覆盖。 |
| [Vojta’s conjecture and strong Bombieri–Lang，A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L296) 及 [B、C](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L370-L460) | A 允许固定任意维光滑固有整簇，含真闭例外。B、C 对数一般型且只在指定几何开集 | [383 的形式化对应](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md) 与 [Sutherland 的独立 Vojta 核验](https://math.mit.edu/~drew/vojta/)。三个 Vojta 挑战各有八项通过，lake comparator 各一项失败。没有把 B、C 的全部纸面推论当作已核验目标。 |
| [The abc conjecture，整数形式](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L137) 和 [变化二元型、标记曲线](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L166-L250) | 整数三项、移动标记及其常数是不同接口 | [Sutherland 的独立 abc 核验](https://math.mit.edu/~drew/abc/) 中 ClassicalABC、EffectiveABC、SharpHigherABC 通过全部可运行检查。MinimalFourTermException 有两项比较器失败。没有从上述记录推出移动标记曲线整条纸面定理已独立核验。 |

MIT 的核验对象是固定挑战定义下的解答。用作比较的目标文件有占位符，实际证明在解答模块。第三方对源码、内核、公理及陈述比较的独立检查和本项目的语义映射分属两层。本项目未重编整套 Lean 工程。Vojta 论文用到 adelic 比较，还用到辅助点、同时接触、切向量及典范行列式，不能把 A.1 本身当作 Vojta 不等式。

## 一　全体计数到底还需要什么

现有 [X.82](proofs/Diagonal_Repulsion.md) 及 [X.84](proofs/Uniform_Genus.md) 所需的有理点情形，记为 VQ。给光滑射影几何整 $W/\mathbb Q$、约化 SNC 边界 $D$ 和很充足 $L$，对任一固定正容差，在某个真闭集及边界外
$$
 h_{K_W+D}(P)\le N_D^{(1)}(P)+\epsilon h_L(P)+O(1).
$$
这里在模型好位每个素数只计一次。论文 A 作此主张且允许有效求出某个例外集。现有两个可逐行核查的形式入口。

* [X.87](proofs/Rational_Vojta_Input.md) 从 TruncatedVojta 的精确目标 TV 构造全部代数点上的模型高度见证。独立比较器的首处不一致在 IsOrder._proof_3，证明对象为域是局部环。
* [X.92](proofs/Effective_Interface.md) 从 EffectiveVojta 的 coverage 与 solve_correct（合称 EV）构造 Problem。取 $K=\mathbb Q,b=1,Y=X=W,f=\mathrm{id}$，一个非空仿射图、生成截面的差及 ModelContact，最小点域的判别式为零。输出真闭集及常数。此处首个不一致是 Generator.height._proof_1，证明对象为列表类型非空。两者的证明项不同不会因其本身改变命题，比较器遇首次差异停止。另两套导出比较接受陈述，内核重放通过。保留未通过项，无反例据此成立。

在固定的乘积上，对无穷边界作保持对数典范类的修改，再吹起小对角。最后的 $F$ 不列边界，得到 $K+D=-\sum E_i+(2m-3)F$。按较小因子定向，$|x|\le N$ 给每个 $h_{E_i}\le\frac14\log N+O(1)$，同余模 $q$ 给 $h_F\ge\log q-O(1)$。因此对 $q\ge N^{1/8+\delta}$ 的点类，在先固定充分大的 $m$ 后，一条固定乘积方程约束其全部 $m$ 元组。[X.83](proofs/Multiple_Moduli.md) 的多模数归纳、X.84 的相对乘积和 [X.85–86](proofs/Rational_Count.md) 的一致曲线界才把此式变成计数。

**接受上述任一外部形式定理和原范围 VI.7 时**，不用再额外假定一个未指明版本的猜想。每个固定 $k\ge1,\epsilon>0$ 有
$$
 M(N)\le A(N)\le\sum_{|x|\le N}R(x)^k\ll_{k,\epsilon}N^{1/4+\epsilon}.
$$
去掉 VI.7 及历史低次计算链仍有 $5/8+\epsilon$ 界。若对 TV 和 EV 均保留意见，上述仍按 VQ 条件结论登记。论文给的算法存在性没有在这里运行，未得到数值门槛。整数三项 abc 在 [X.79–81](proofs/Radical_Transfer.md) 中另有确切用途，与此处高维依赖分开。

## 二　变化曲线的高度和点数

《The abc conjecture》的曲线主张针对光滑几何整 $C\subset\mathbb P^m_K$，嵌入次数 $d$，亏格 $g$，由有界次数、数目的非零式 $F_i$ 按概形定义，标记 $D$ 为 Galois 稳定有限集。对 $P\in C(K)\setminus D$ 有
$$
 ((2g-2+|D|)/d-\eta)h(P)
 \le N_{D,K}^{(1)}(P)+O\bigl(1+\sum h(F_i)+\sum_{Q\in D}h(Q)+\delta_K\bigr).
$$
常数只依赖正容差及这些复杂度、域次数和标记数的上界。截断判据在分裂标记的扩域中用本原约化，再按底域的有限素位计一次。这里不能任意删掉模型随曲线变化时的坏素数。一条平面像奇异时先分层取相对正规化，不能直接代入。

这给逐点估计，只有当曲线数据的高度相比点的高度足够小且截断项受控时，才能直接排除大点。空标记且 $g=1$ 时系数为负。对 $g\ge2$ 或增加标记，X.84 插值得到的 $O_d(\log B)$ 系数预算一般仍与点高度同阶。把某个 $P$ 当新标记还要支付 $h(P)$。仅此一步不能给 $B^\epsilon$ 点数。已有解法用单个相对乘积支付一次底典范费用，再以 $(m-2)h_F$ 超过该费用。伪有效性输入来自 [Berndtsson–Păun 推论 0.2](https://arxiv.org/pdf/math/0703344#page=3)，条件和改造步骤见 X.84。只有这一乘积和 X.83 的重叠论证承担现有计数中的统一性。

## 三　六十次二进族的有理下降

[X.77](proofs/Degree_Sixty.md) 给 $x,y,z$ 次数为 $40,29,60$ 的解，系数所在二进局部片九维，种子为 $(0,1,-2)$。[X.78](proofs/Free_Moduli.md) 给去缩放后八个像参数。把其中一个代数点的全部系数记为 $\xi$，令 $L=\mathbb Q(\xi)$，嵌入 $\mathbb Q_2$ 后取 $K=L(i)$。用 $K$ 是为了满足全虚假设，所指定的二进位可再延拓。把 $(1,\xi)$ 视为一腿张量，或把一个满秩微分子矩阵视作相距一的两腿张量。这给 [A.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L326-L423) 的实际输入。

记 $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$，$F_v$ 在有限处为最大范数，在复处为系数 Euclidean 范数，$\lambda>0$。A.1 的两个不等式相加给
$$
 0\le \sum_v n_v\big(H(T)+\lambda\log F_v(T)-\mathbb E P_v(T)\big)
          \le \lambda \sum_v n_v\log F_v(T).
$$
矩阵在此放置下 $H$ 是秩的自然对数。标量时直接是积公式，一腿情形至多从这个代入得到高度非负及比较差的预算。已知一个地方非奇异，未给右边的绝对上界，也未给各共轭系数相等。对 $U^2=17$ 附加九个自由变量即有反例，$17\equiv1\bmod8$ 给二进光滑开片，代数点可二进稠密，却无普通有理 $U$。这反驳的是仅靠这些局部输入的推理。

[Arithmetic transport 的 H1–H2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13781-L13974) 需要固定族的极化整权零 Hodge 变分、穿孔直线、相容的二幂层、单值群生成条件及惯性相容测试。还要两组复嵌入，各自概率至少 $\delta$，满足 $1+\log k+h_b+A=o(\delta S)$ 等。结论比较选取后的极限位移并给条件熵下界。X.77 的一个二进素位不提供这些数据。没有把这种比较用作有理下降判据。

可操作的替代是固定足够多的有理参数后先证明所得点孤立，再用算术 Bézout 给共轭总高度上界，用大精度格验证候选。这一步在另一条 [X.89](proofs/Ternary_Seeds.md) 三进四阶对称像上已实现。[X.90](proofs/Weighted_Certificate.md) 及 [X.91](proofs/No_Rational_Quartic_Symmetry.md) 用 $3^{420000}$ 和二维格严格排除该特例。此例没有调用 A.1，也不处理 X.77 所有自由参数。即使在 X.77 排除若干孤立纤维，也不能外推至整个解析片。

## 四　谱泛函与圆法余弧的实际检验

对 [X.64–70](Integral_Point_Lower_Bounds.md) 的乘积权 $W=W_x W_{yz}$，令 $e(t)=\exp(2\pi i t)$。自然的两腿矩阵以 $x$ 为行、$(y,z)$ 为列，
$$
 T_\alpha(x;(y,z))= W_x(x/B^4)e(\alpha x^3)
             W_{yz}(y/B^3,z/B^6)e(\alpha(z^2+y^2z-2)).
$$
它的所有元素之和就是 $S_B(\alpha)$。当支撑非空且权非零时，它在**每个**实数 $\alpha$ 都是非零秩一，Frobenius 范数也完全不随 $\alpha$ 变。两点距离一的几何谱泛函为零，任意张量幂仍为零。由此可见这一具体代入无法区分零频、主弧与余弧。三腿拆开 $y,z$ 时相位 $e(\alpha y^2z)$ 可以贡献秩，但对 $x$ 的收缩仍需真正的相消。即使秩相同、范数相同，全一向量和正负交替向量的坐标和也可分别取最大值及零。

论文 §1 的定量结论假定 $Y$ 是若干共享指标对角张量的乘积，$Y=Z+G+L$ 逐项满足 $Z\in2^{-b}\mathbb Z,\ G\in2^q\mathbb Z$ 且
$$
 \log_2(1+3\|L\|_F/\|Y\|_F)+b/(b+q)<1.
$$
它给低谱近似的代价下界。这里一般的复相位数组未提供这种分解，固定有理 $\alpha$ 时相位成为代数数也没有同时满足该误差预算。[有限素位转移定理](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240) 另需复嵌入上的统一低谱证书及足够强的有限位逼近。尚无把有符号积分的负方向换成上述量的证明。X.69 的正主项和小主弧误差均照旧保留。

## 五　原曲面的高度、稠密性及另一条直接途径

对普通射影三次曲面及无穷远尖点，三次吹起后的对数典范类为 $-E$，见 X.82。它与任一充足类的交为负，故连伪有效都不满足，尤其不满足论文 B、C 的对数一般型假设。给边界增加仿射除子虽会改变正性，相应接触素数也将进入右边，不能沿用原整点的零截断。高维乘积排斥允许类数随高度增长，无法推出有限条曲线覆盖。稀疏的整数集也可能 Zariski 稠密。

新的入口是正式目标 [SharpHigherABC](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L30-L63)。定位依据为实际声明与 [383 目标表](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md)。不要依据源码中简单的 Theorem B 注释把它等同于两篇论文中任一同序号定理。四项形式已有非零齐次例外多项式。只做单点代入无法删掉它。

[X.93 的六项拼接](proofs/Six_Term_Repulsion.md) 取两个点，使用 $x^3-X^3$ 作新因子。六项比值支配整个零和超平面，例外式在原曲面乘积上不恒为零。逐素数核算公共因子后，在固定真闭集外得到 $|x-X|\gcd(x,X)^2\gg_\rho N^{1/2-\rho}$。短区间与一致曲线计数把例外全部计回。其深层输入仅为已列 HA₆，与 TV、EV 的检查记录分开。尚未获得绝对高度界、非稠密性或无穷构造。

## 六　避开两项 Vojta 形式入口的改进

现有两种不同强度的计数结果。较强的 $1/4+\epsilon$ 次幂用 TV 或 EV，再用 VI.7。以下给出**完全不调用这三个输入**的次线性界。外部非经典输入为 [SharpHigherABC 的 $n=5$ 特例](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L50-L63)。[MIT 核查页](https://math.mit.edu/~drew/abc/)、[目标比较日志](https://math.mit.edu/~drew/abc/logs/SharpHigherABC.judge.log) 和 L28 复现信息〔原档〕 将它与四项例外定理分开。它允许任意非零整数零和六元组，需排除前五项上的一个固定非零齐次多项式的零集。对 $\mathbb Q/\mathbb Q$ 消去判别式和相对分歧后，剩下的是对本原射影高度和不等赋值根基的比较。

对两点用小因子定向，写 $a=x^3,c=X^3,d=a-c$，用新六项
$$
          (2d^2,\ 2cd,\ acz^2,\ acy^2 z,\ -a^2 Z^2,\ -a^2Y^2Z).
$$
它们之和恒为零，且比值可恢复两点的 $a,z^2,c,Z^2$。若只知道和为零，尚不能让外部例外式有效。正是此恢复性质保证拉回后仍是固定真闭集。

若 $J$ 是六项公因子、$R_T$ 是各项赋值不全相等的素数之积，[X.95](proofs/Primitive_Six_Terms.md) 加强到
$$
            J R_T\le 8|d|\gcd(x,X)|xyzXYZ|.
$$
最紧的奇素数处，若 $v_p(x)=v_p(X)=h>0,\ v_p(d)=3h$，其他四坐标是单位，则六项的阶恰好都为 $6h$，这个素数无需计入。由此在真闭集外得 $|x-X|\gcd(x,X)\gg_\rho N^{1/2-\rho}$。C34〔原档〕 核对了 5616 对的 63992 次局部检查，并给去掉公因子时上述全局原始代数界的跨尺度反例。一般结论来自逐素数证明。

短区间的点多数要么在一致有界次数的曲线上，要么与选中的点共享一个大因子。[X.94](proofs/Iterated_Common_Divisor.md) 保留此因子再分段，使下一轮的可选底数变少。[初等补证](proofs/Short_Interval_Supplement.md) 对 $x$ 次数一的曲线直接用结果式，次数至少二的曲线用只缩短 $x$ 的行列式。全部计回得
$$
             \boxed{\quad M(N)\le A(N)\le\sum_{|x|\le N}R(x)^k
                        \ll_{k,\epsilon}N^{3/4+\epsilon}.\quad}
$$
$k\ge1$ 固定，$\epsilon>0$ 任取。于是采用 HA₆ 即得到第十阶段 §7.2 所问的 $M(N)=o(N)$ 和 $A(N)=o(N)$。这没有给上界的正向匹配，不能据此判定有限。首稿反解式已更正多余的一个分母 $c$，完整恢复公式见 X.93。[R66](certificates/review/Six_Term_Audit.md)、[R67](certificates/review/Iterated_Audit.md) 已核对修订版。

## 七　12 月 15 日复审补记

已交付 [B35r 的逐项独立复审](certificates/recheck/Six_Term_Recheck.md) 与 L29r 的文献补查〔原档〕。X.93–95 的手工推导已核到 $3/4+\epsilon$。其中曲面几何整性也可由判别式关于 $x$ 的奇数极阶直接看出。任取 $0<\eta\le\rho/54$ 即可支付根基上的容差。若只接受一个固定的 $0<\eta<1/17$，则由 $\max |T_i|\ll J R^{1+\eta}\le(JR)^{1+\eta}$ 同样得到正间距指数 $\beta=9/(1+\eta)-17/2$，将 X.95 的 $1/2$ 替换为 $\beta$，取 $\gamma<\beta/2$ 即得 $N^{1-\beta/2+\epsilon}$。这仍然给密度零。

文中及 X.93 的“全部检查”仅指第三方页面报告的可运行检查。应区别新版随附工具不能处理旧版导出，及使用版本匹配的工具逐模块重放。MIT 页在 Lean 4.34.1 下报告 abc 依赖 1189/1189、Vojta 依赖 1789/1789 通过内核及对应 lean4lean 重放。这不会消去 Vojta 与四项例外的比较器差异。未在本机自行重建外部工程。

下一步把六十次分支中依赖参数选择的下降问题换成种子处的有限阶曲线展开。这属于项目自身的代数论证，未将原稿中的张量不等式当作有理下降定理。

## 八　对六十次下降的进一步实际处理

[有限阶下降 X.96–97](proofs/Jet_Descent.md) 在一般位置把系数域识别为种子处 $y(x)$ 前 29 项的值域。只有前八项可直接作局部坐标。结合 [X.98–99](proofs/Local_Growth.md) 和 [X.100–101](proofs/Real_Gluing.md)，六十次、指定整种子、普通射影类 $20H$ 的参数条件在实、二进、三进各自成立。未证这些点位于同一分支。另在次数可能大得多的 [X.102](proofs/Conjugate_Gluing.md) 得到一个真正的有理定义未标记几何分支及其所有地方点。X.103 给出一个形式边界上无法直接取整种子的具体原因。以上均为本项目的新增推导，没有使用一般 adelic comparison。仍然没有从谱泛函推出这个参数分支的有理点或圆法余弧所需的有符号估计。

## 九　恢复后对固定分支的截断接触

[X.122](proofs/Excess_Divisors.md) 采用 VQ 与 [SharpHigherABC 的四项情形](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L30-L63)，允许未知的固定例外式。给原边界添上原曲面内部的固定除子，计入普通尖点和两条光滑支二阶相切的解消代价。由此得到在一个共同真闭集外，特定函数值的二次以上素幂总对数至多为底数对数的一半加任意小比例。

[X.123–124](proofs/Primitive_Open.md) 把这个估计用在四个坐标的纤维参数、三次预解式的导子和同源商上，给出固定的共同例外集。几何论证和各纤维的条件核对见 [R90](certificates/review/R90.md)、[R91](certificates/review/R91.md) 及 [B45](certificates/recheck/B45.md)。外部输入的核验状态沿用本页开头的表。例外曲线本身还需另行处理。另一个针对三倍及更高倍的证明直接使用三项整数 abc，见 [X.125](proofs/Triple_Global.md) 及 [X.126](proofs/All_Higher_Multiples.md)。
