> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 复现与证书

2026-12-14 已在 Windows、Python 3.12.10 和 .NET Framework C# 编译器环境中从项目副本完成 全流程复跑〔原档〕，退出码 0。证据包括有限域穷举、符号恒等式和有限高度实验。没有 Lean 内核核验。

## 入口

在第五阶段目录使用以下命令，Python 不要加优化选项。

~~~powershell
python -B check_archive.py
python -B replay.py
python -B replay.py --full
~~~

[复跑器](replay.py) 在当前工作目录建立临时副本，模型生成和编译均在副本中，成功或失败时清理该临时目录。默认复算 Python 证书和已存日志的合计。完整模式额外编译执行以下五个 C# 程序，逐行比较非空输出，忽略行首尾空白。默认编译器为 Windows Framework64 v4.0.30319 的 csc.exe，可用 `--csc` 指定兼容编译器。本阶段使用 [J1](../cross_stage/verify_degree_five.py) 的既有低次全量结论，没有把那次历史全扫计作本次独立运行。

## 采用的有限域计算

| $\deg x,\deg y,\deg z$ | $q$ 遍历数 | 通过点值筛的 $q$ | 精验的 $\lambda$ | 平方命中 |
|---|---:|---:|---:|---:|
| $7,9,3$ | 4,798,248 | 1,457 | 2,934 | 0 |
| $8,9,6$ | 66,408,888 | 34,601 | 71,258 | 0 |
| $6,6,6$ | 392,952 | 861 | 1,830 | 0 |

- 一次范数因子用 [NineThree.cs](certificates/compute/NineThree.cs) 与[原始输出](certificates/compute/NineThree.expected.txt)。以 $P=T^3-6bcT-2b^3-4c^3$，$r_0=(b^2T-cT^2+4bc^2)/(b^3-2c^3)$，遍历 14 个 $[b:c]$ 及全部首项非零的四次 $q$。令 $x=r_0+Pq,\ z=\lambda P$，直接测试 $G=(2-x^3)/(\lambda P)-\lambda P$；[点值与公式抽查](certificates/compute/verify_masks.py) 另有 3,744 个标量测试。
- 二次范数因子用 [DegreeSixFinal.cs](certificates/compute/DegreeSixFinal.cs) 与[最终输出](certificates/compute/DegreeSixFinal.expected.txt)。先验证 $(2T+1)^2$、一个非平方和 1,404 个二项式平方，再跑两种次数。遍历 32,955 个 $A$，其中 32,746 个给可解的唯一余式。
- 三组全部另用 [IndependentSweep.cs](certificates/independent/IndependentSweep.cs) 复算。[44 行分组输出](certificates/independent/IndependentSweep.raw.txt) 由复跑器自动合计，与上表相同。它使用通用余式矩阵与分量范数，复用下述 ResidualMap 的部分有限域运算，与前两个程序的主循环不同。三组共用同一完备性论证。
- **弃用** DegreeSix.cs〔原档〕 及其两个旧日志。旧式已得 $z=\lambda D$ 后误用 $-\lambda z$，且平方根递推只除以 2。中间修正版只处理第一处。两者均不进入验收。以 [最终版](certificates/compute/DegreeSixFinal.cs) 与独立版为准。原作者工作区和旧原件均保留。

当 $z$ 为九次且 $x$ 次数至多七时，遍历下列两套三次 $A$ 规范化。$s$ 固定后，每次有 $2197^2$ 组低阶系数。

1. [NormNine.cs](certificates/lead/NormNine.cs) 加入 Frobenius 对称，七个 $s$，[四条命中](certificates/lead/NormNine.expected.txt)。该程序用十点评值插值出范数。
2. [ResidualMap.cs](certificates/lead/ResidualMap.cs) 参数 13，不使用额外 Frobenius，十五个 $s$，[十二条命中](certificates/lead/R13.expected.txt)。用三分量范数公式及矩阵消元。两条程序均以系数长除及回乘判平方。完整性证明见 [V.9](Degree9_Polynomial_Maps.md) 和[独立核查](certificates/review/Nine_Audit.txt)。

平方判定精确地从最高次项取根 $h_m\ne0$，向下解 $2h_m h_i$ 的线性方程，最终回乘。分别保留一个正负代表；[正规化脚本](certificates/lead/disc_proof.py) 补全两符号，核四条与十二条的等价性及全部 24 个 $18\times18$ 行列式，输出 [disc_proof.log](certificates/lead/disc_proof.expected.txt)。这些代表的计数依赖规范选择。

## 定参数的实际构造试验

[Canonical.py](certificates/canonical/Canonical.py) 给出四个初值及 $13^8$ 级别的完整系数。[RationalSearch.py](certificates/rational/RationalSearch.py) 从 24 条检验记录出发，取 $1\le a,b\le12,\ \gcd(a,b)=1,\ r=a/b$ 的 91 个值，分别提升两支至 $N=13^{40}$。对每一步解雅可比线性方程，并在最后验证全部 19 个系数，见[完整日志](certificates/rational/RationalSearch.raw.txt)。负参数通过 $y$ 变号后源反射处理，$x_0$ 不变。

对每个余数 $u=x_0\bmod N$，若 $x_0=A/B$ 为既约有理数，则 $(A,B)$ 属于由 $(N,0),(u,1)$ 生成的格。除原程序的扩展 Euclid 重构外，[独立格验证](certificates/rational/lattice_check.py) 用整点 Gauss 约化把基变成 $\|v\|\le\|w\|,\ 2|\langle v,w\rangle|\le\|v\|^2$。于是
$\|iv+jw\|^2\ge(i^2-|ij|+j^2)\|v\|^2$，非零整数组合下 $v$ 最短。182 个格的最小平方长度为 [969179252134320742441681281308245718442065](certificates/rational/lattice_check.expected.txt)，大于 $2\cdot10^{40}$。因此在本参数范围，连单个正规系数 $x_0$ 的分子绝对值和分母都不超过 $10^{20}$ 的可能也已排除。这个计算没有限制更大参数或更高的 $x_0$。

## 其他文件

[系数生成器](certificates/model/grechuk22_v.py) 产生[稀疏系数方程](certificates/model/equations.json)，包含八个单极点次数表条目及四个 Laurent 型，已用标准库重算。八条中含约化型，不能理解为八类实际曲线。演示中的 $Y^2$ 是候选平方多项式，未取到平方根就不构成解。模 7 试算、2 和 3 的普通整模型第一层提升及最初微分秩检查保存在 [lead 子目录](certificates/lead)，均不参与排除证明。

子代理原始说明中的相对位置以各自的工作目录为准。为独立复跑，归档的 RationalSearch 只把初值表路径改为同一证书树中的 lead/disc_proof.log。所有正式命令以本页和 replay.py 为准。
