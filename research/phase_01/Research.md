> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Grechuk 的大小 22 方程：研究记录

12 月 1 日得到无须指定种子或系数高度的部分定理：在极点阶 $(3,3,3)$、像在 $y\mapsto-y$ 下不变的非平面六次分支中，只有有限多条有理候选像曲线。决定这些像的参数满足一条亏格至少为 4 的平面曲线。另检查了全部 121,589,942 个非零有理 $h$（既约分子绝对值、分母均至多 10000），在其余有理系数任意的情形下没有可用构造。[完整数学论证](PellCritical.md) · [参数曲线系数](PellCriticalFactors.json) · Lean 验证记录〔原档〕

11 月 30 日续查了三次 Pell 对称分支。固定目标种子后可把三个自由系数归结为两个有理变量；精确结果式已排除若干经过已知整数解的构造，包括先前确能在 $13$ 进数上提升的种子。[固定种子的证明与计算证书](PellAnchors.md)

第三轮证明了任意固定有理二次图像 $x=ay^2+by+c$ 上只有有限个整数解，排除了三次 Pell 候选的整个尖点分支。[数学证明](QuadraticGraph.md) · [Pell 筛选、局部提升与剩余分支](PellRound3.md) · 第三轮 Lean 编译记录〔原档〕

第二轮的新增证明、复核结果和未解障碍见 [整数构造与障碍](RoundTwo.md) 和 [几何证明与实验](RoundTwoGeometry.md)。本轮的四个 Lean 定理见 [RoundTwo.lean](RoundTwo.lean)，对应运行记录见 RoundTwoVerification.txt〔原档〕。运行复核命令时将文件名换为 RoundTwo.lean，项目默认构建已包含两个模块。

**截至 2026 年 11 月 29 日，本次研究未证明整数解集无限。** 原命题及整数域保存在 Proof.lean 中。MathematicalProof.md 给出部分结论的人类证明，Verification.txt 记录实际编译结果。主要进展是排除了任一固定偶二次代换 $x=ay^2+b$，并找到了一个排除特定四次参数族的模 11 障碍。

## 原题与公开进展

Grechuk 用各单项式的 $|c|2^{\deg}$ 之和衡量大小。本题大小为 $4+8+8+2=22$。查到的开放问题清单为 2026 年 10 月 29 日修订的 v11；第 5 节 Problem 4、表 6 第一项逐字对应本题。该表在 $H\le24$ 内列出六个尚待判定解集有限性的方程。[Grechuk 原文及表 6](https://arxiv.org/html/2404.08518v11#S5) · [版本记录](https://arxiv.org/abs/2404.08518v11) · [2024 年专著](https://doi.org/10.1007/978-3-031-62949-5)

Epoch 的原始说明列出九个方程，数学任务是证明每个方程有无穷多整数解。公开网页的可自动评分任务只要求为每式提交三组 $|x|>10^{50}$ 且 $x$ 不同的解。2026 年 3 月 5 日更新中，前两条已解方程为 $z^2+y^2z-z+x^3+2=0$ 和 $z^2+y^2z+x^3+x+1=0$；作者随后解出 $z^2+y^2z+x^3+x-1=0$。在查阅的来源中，没有找到本题的公开证明。[Epoch 原始说明，第 3 页](https://epoch.ai/files/open-problems/small-diophantine.pdf) · [Epoch 题页及更新](https://epoch.ai/frontiermath/open-problems/small-diophantine)

另核对了 11 月的新成果。Grechuk、Go、Eisenberg 的 11 月 23 日预印本报告了仿射曲线、广义 Fermat 方程、平面四次曲线及其他齐次方程的结果。Grechuk 11 月 27 日的参数化论文定理 B 要求右侧多项式在至多二次扩域内完全分裂。本题的 $x^3-2$ 在 $\mathbb Q$ 上不可约，而两个因子 $z,z+y^2$ 还要满足差为平方，故不能直接套用定理 B。[11 月 23 日预印本 v2](https://hexagonmath.org/2610.00531v2) · [11 月 27 日预印本 v2，定理 A、B](https://hexagonmath.org/pdf/2610.00569v2)

## 相近方法怎样启发了本次尝试

| 已解情形 | 可借鉴的方法 | 在本题中的检验 |
|---|---|---|
| $Y^2+Z^2=X^3-2$ | 令 $X=t^2+2,\ Y=t^3+3t$，剩下 $Z^2-3t^2=6$；有种子的 Pell 方程可以迭代 | 本题要求两个因子的差恰好是平方；下面构造出来的锥曲线遇到整除障碍。[Epoch 说明，式 (6)](https://epoch.ai/files/open-problems/small-diophantine.pdf) |
| $Y(Z^2-Y)=X^3+2$ | 适当二次代换让判别式分解为多项式平方与二次式之积 | 该方程的判别式常数项为 $-8$，本题为 $+8$。对本题重新计算得到第 2 节的固定偶二次代换有限性。[MathOverflow 原构造](https://mathoverflow.net/questions/411958/on-the-smallest-open-diophantine-equations-beyond-hilberts-10-problem) |
| $z^2+y^2z+x^3+x+1=0$ | 匹配次数 $(4,3,6)$，再令两个六次因子之差为平方 | 同样的次数与奇偶结构，在本题基点 $(1,0,\pm1)$ 上遇到模 11 障碍。[Epoch 公布的参数化与恒等式](https://epoch.ai/files/open-problems/small-diophantine-two-families.pdf) |
| $y^2+x^3y+z^2+1=0$ | Grechuk 和 Agbanwa 证明 $x^6-4$ 无穷多次可写成两平方和 | 配平方后，本题仍要求变化的三次多项式、四次幂与平方之间的精确关系；上述表示定理没有直接给出所需的整数点。[Grechuk 与 Agbanwa，arXiv:2607.06627](https://arxiv.org/abs/2607.06627) |

## 从三次域的范数到切线障碍

取 $\theta^3=2$ 及 $\alpha=-9+6\theta+2\theta^2$。选择这些系数是为了让平方中 $\theta^2$ 的系数消失；直接计算有 $\alpha^2=129-100\theta$。其特征多项式为

$$F(t)=N(t-\alpha)=t^3+27t^2+171t-383.$$

令 $G(t)=-F(-t)$。乘积为 $2\,000\,000-(129-t^2)^3$。于是若取 $x=(129-t^2)/100$，则 $F/1000,\ G/1000$ 的积恰为 $2-x^3$。两因子的顺序给出两种可能的平方差，消去 $t^2$ 得 $5y^2=\pm(31-27x)$。两种符号均已严格排除。更换其他因子比例会改变因子差，此步没有排除那些选择。

从这次失败可以得到更一般的结论。将 $x=ay^2+b$ 代入判别式，所得六次曲线或者有亏格 2，或者对应于 $v^2=u^3-2$ 的有理切线。若一条这样的切线能给出整数 $x,y$，其切点分母必为 1。这正好把问题推回已经排除的两条切线。证明和文献在 MathematicalProof.md 第 2 节。它解释了为何扩展**偶**二次代换的系数搜索范围也无法用这条路得到无穷族。

## 可复算的计算实验

experiments.py 使用整数平方根、Python 任意精度整数、标准库有理数与 SymPy 的精确多项式运算。实测环境为 Python 3.13.5、SymPy 1.13.3。运行命令为 `python experiments.py`。这些运行结果用于发现候选式；Lean 源码不读取脚本或其输出。

**整数点。** 穷尽 $-5000\le x\le5000,\ |y|\le1000$，对 $z$ 不加边界。先取 $y\ge0,w\ge0$，以整数平方根、精确平方比较和奇偶检验恢复 $z$，再按 $y\mapsto-y,\ z\mapsto-y^2-z$ 还原并计数。得到 33 个对称类、130 个不同的有序三元组、32 个不同的 $x$。在这个范围内，最小和最大的可行 $x$ 分别给出 $(-2212,301,68169)$、$(4557,890,-146603)$。两个三元组已在 Lean 中单独验算。

**一般二次代换。** 令 $x=(ay^2+by+c)/d$。取 $0<|a|\le36,\ 0\le b\le36,\ |c|\le36,\ 1\le d\le32$，且四个系数的最大公因数为 1。取 $b\ge0$ 利用了 $y\mapsto-y$。将判别式乘以 $d^3$ 得到整系数六次式 $H=d^3(Y^4+8)-4(aY^2+bY+c)^3$。若提取平方因子后剩下的多项式次数至多为 2，则 $\gcd(H,H')$ 的次数至少是 2。对不整除 $ad$ 的素数 $5,7,11,13$ 中的每一个，先用模素数的最大公因式作必要条件筛选，再在有理数上精确分解。常数 $d^3$ 会影响平方类，所以搜索只用它判断次数。

共筛查 5,733,120 组系数，2,187 组通过模筛。精确检验仅留下下列两式，恰好对应前述切线。

| $(a,b,c,d)$ | $H(Y)$ |
|---|---|
| $(-5,0,31,27)$ | $(Y^2+10)^2(500Y^2+383)$ |
| $(5,0,31,27)$ | $-(Y^2-10)^2(500Y^2-383)$ |

**四次参数族。** 对 $x=1+bt^2+at^4,\ y=qt+pt^3$，用判别式条件逐次消去 $w=2z+y^2$ 的三个系数。模 11 的有限引理和加权赋值论证排除了任意有理系数的这种非恒定族，详见 MathematicalProof.md 第 3 节。还测试了不同的有理基点：在 $Y^2=X^3+2$ 上取 $P=(-1,1)$ 的前二十个正倍点，令 $x(0)=-X,\ w(0)=2Y$，保持相同的次数和奇偶性。对这二十个中心，脚本逐个找到了模 $5,11$ 或 $13$ 的障碍。这项扩展是计算实验，Lean 的有限域证书覆盖正文所用的中心 $x(0)=1,\ w(0)=2$。

## 编译与复现

本目录是独立的 Lake 项目。lean-toolchain 固定 Lean 4.19.0；lake-manifest.json 锁定 Mathlib 提交 `c44e0c8ee63ca166450922a373c7409c5d26b00b` 及全部传递依赖。本机使用官方 Windows x86-64 发行包。在可以调用对应版本 Lake 的终端中，进入本目录运行下列命令。保留随附的清单即可使用锁定的依赖。[Lean 4.19.0 发行包](https://github.com/leanprover/lean4/releases/tag/v4.19.0) · [Mathlib 项目说明](https://leanprover-community.github.io/install/project)

~~~sh
lake exe cache get Mathlib.Data.Finite.Prod Mathlib.Data.Int.Interval Mathlib.Data.Set.Finite.Lattice Mathlib.Tactic.IntervalCases Mathlib.Tactic.Linarith Mathlib.Tactic.LinearCombination Mathlib.Tactic.NormNum Mathlib.Tactic.Ring
lake build
lake env lean -t 0 -DwarningAsError=true Proof.lean
~~~


~~~powershell
~~~

最后一条 Lean 命令输出开放命题的定义、已证等价定理的类型，以及各已证定理的公理清单。Verification.txt 记录本次运行的输出、退出码、版本和源文件哈希。

## 尚缺的论证

目前对给定 $x$ 可以枚举所有候选因子。本题要求跨越无穷多个 $x$，保证至少一对因子的差为平方。相同 $x$ 上的变号与交换根只能生成有限轨道；固定偶二次代换也只能给出有限个点。现有结果尚未构造出 $x$ 无界的整数解列，也未给出能代替这种构造的全局计数下界。
