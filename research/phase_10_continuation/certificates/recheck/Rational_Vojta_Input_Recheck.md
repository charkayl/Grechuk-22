# B33 独立复审记录　X.87

核对 Rational_Vojta_Input.md、指定提交的原始目标、相应 Mathlib 定义和外部核验记录。只查阅源码和小型日志，未下载大型导出，未在本机编译或重放解答。

## 结论

接受指定 TV 陈述作为外部定理时，可以在通常数学语义下推出 X.82 和 X.84 所用的 VQ。未发现靠空前提、非构造选择未定义、截断和退化或高度符号倒置而失效的问题。建议修正原稿第 4 项标架的表述。应先在模型的约化点邻域选标架，再限制到泛点。任意泛点标架未必能延拓为约化点处的标架。

外部解答的核验状态与上述数学蕴涵是两个问题。本文没有证明比较器全部通过，也没有把 TV 到 VQ 的人工对照或其后的项目推论形式化。

## 一　核验对象与证据限度

直接读取[指定提交的 raw 目标](https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean)，实测 18,745 字节、425 行。文件 SHA-256 为
`40579f10fd952a2a24a3642dadcc10ccbeac8b6eb8e855a7f70341d2960b770b`，与 [MIT 核验的目标文件摘要](https://math.mit.edu/~drew/vojta/logs/challenge-files.sha256) 相同。[第 281–292 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean#L281-L292) 给出目标 OAI.NumberTheory.Vojta.truncated_height_inequality，文件内的占位证明本身不提供解答。

[Sutherland 的核验页](https://math.mit.edu/~drew/vojta/)及[失败日志](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.judge.log)确认 lake comparator 以非零状态退出，首先报告 IsOrder._proof_3。[差异摘录](https://math.mit.edu/~drew/vojta/logs/comparator-mismatch.txt)显示该辅助定理两侧均断言域为局部环，证明项来自不同实例路径。命题证明无关性适用于这个差异。比较器在此停止，不能由此推断所有其他辅助常量也已经逐一通过相等性检验。

[olean 比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.olean-compare.log)、[con-leche 导出比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-leche-compare.log)和 [con-ron 导出比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-ron-compare.log)均逐名列出 TV 与解答的对应关系。[默认核](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.lean-default.log)及[加强检查核](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.lean-paranoid.log)的导出重放均以状态零结束。[公理日志](https://math.mit.edu/~drew/vojta/logs/axioms.log)对该目标列出 propext、Classical.choice、Quot.sound。以上均为第三方记录。

## 二　目标量词与几何对象

TV 先固定数域、光滑固有整簇、正规交叉理想层、大线丛、计数模型、次数上限和正误差，再给包含边界支集的真闭集 $Z$。接着对满足 Weil 的两高度给常数，最后对全部代数点及其最小定义域见证施加支集避开 $Z$ 和次数上限条件。取 $K=\mathbb Q,r=1$ 时下述构造满足全部前提。尤其 $Z$ 和误差常数不依赖被计点或约化素数。

* 光滑射影几何整 $W/\mathbb Q$ 满足目标的几何前提。对约化 SNC 边界取其可逆理想层。idealAt 在仿射邻域的理想映至茎后正给局部理想。[Mathlib 的 support 定义](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/AlgebraicGeometry/IdealSheaf/Basic.lean#L307-L332)为共同零集。简单正规交叉时，局部理想由正则参数系中不同成员之积生成，单位倍不变。恒等 étale 图可用。仅在几何上分支时取分裂分支的 étale 邻域。空边界取单位理想、空积、空支集。
* 取很充足线丛 $A$。Hilbert 多项式的首项为正，故某个固定自然数倍的截面维数对所有充分大幂都支配 $n^{\dim W}$，满足 Big。若从充足线丛开始，可取其很充足幂 $A=L^a$，并把 TV 的误差换成 $\epsilon/a$。
* [锁定 Mathlib 的相对导子定义](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/Algebra/Category/ModuleCat/Differentials/Presheaf.lean#L54-L64)要求各开集上的加法映射满足 Leibniz 法则、与限制相容且杀掉基底函数。通常的相对微分层代表此函子，局部基在光滑情形给恒定秩。Alt 要求局部交替多线性映射与限制相容，因此层的最高外幂满足其泛性质。泛性质保证任何合格 Canonical 都同构于 $\omega_W$。
* $\mathcal O(D)$ 的自然截面给 LineOf 的见证。反向，从该见证的截面得到对偶线丛到结构层的映射，在每个茎因非零因子而单射，像恰为边界理想层。因此其线丛同构于 $\mathcal O(D)$。IsLogCanonicalBundle 的可选对象确实存在，任何选择均同构于 $\omega_W(D)$。可把以下模型的泛纤维同构直接复合到被选对象上。

## 三　点域、计数模型与截断

在固定有理射影嵌入中，代数点的齐次坐标比生成有限扩张 $F/\mathbb Q$。它给出该点的下降，任何可定义该点的中间域都包含这些坐标比，故满足 FieldOfDefinition 的极小性。对有理点取底域在代数闭包中的像，次数为一，绝对判别式为一，归一化对数判别式为零。

[Set.integer 定义](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/RingTheory/DedekindDomain/SInteger.lean#L61-L74)在 $S_0$ 以外各素位要求整性，基域为 $\mathbb Q$ 时即 $\mathbb Z[1/S_0]$。在这一基底上取 VQ 所用的固定射影模型，具有所需的固有性和泛纤维拉回方块。必要时扩大固定坏素集，截断计数至多变化一个固定常数。对次数一的点，Good 正好排除 $S_0$。

Hit 使用的是原数域的赋值环。好素位上固有性给延拓，分离性给唯一性。对 $\mathbb Q$ 而言，任何给定泛点映射的这种延拓与基底结构相容，因为相应局部化的整环映射唯一。模型中边界的拓扑闭包与通常闭包的支集相同。避开边界的点在整模型上的截面仅在有限多个素数处碰到边界，故有限支撑求和确实是逐素数计一次 $\log p$，不乘交数。空边界时恒为零。计数模型与下面定义高度用的整模型不必相同。

## 四　Weil 的统一见证

必须同时对整个 $\operatorname{AlgPt}$ 给出函数。固定任一所需线丛 $L$，写成 $L=L_+\otimes L_-^{-1}$，其中 $L_+,L_-$ 是有理定义很充足线丛。把两个嵌入的联合像在两个射影空间乘积的 $\mathbb Z$ 模型上取概形闭包。所得模型固有，其泛纤维由联合嵌入同构于 $W$。限制 $\mathcal O(1,-1)$ 即得延拓和泛纤维同构。先对单个超平面丛验算，再按张量差取商。

对每个概形点的茎选首个在该点非零的坐标截面 $X_j$ 作基，令基的坐标为一。对任何复值点取
$$
 \operatorname{scale}=|X_j|/\max_i |X_i| .
$$
这是正数，对复共轭不变，因为概形支点和所选 $j$ 不变。连续性要求作用在局部标架的范数上。若一张图上 $X_i\ne0$，标架写成 $s=uX_i$，则不论所选茎基如何改变，目标第 232–238 行的被检函数都等于
$$
 |u|\big/\max_k |X_k/X_i|.
$$
在任一进入该图的仿射开集上再用主开集细分，正则函数为环元之商且分母不为零，在逐点取值拓扑下连续。由此满足整个 Hermitian 的量词。两超平面丛取差时标架范数和尺度均用相应比值。

### 有限位 IsOrder

令 $x$ 为任一代数点，$P$ 为任一 FieldOfDefinition，$F=P.F$。取 $F$ 中一组齐次坐标 $X_i$。令 $v_w$ 为加性离散赋值，均匀元赋值一，忽略坐标零项求最小值。此处目标改用完备域的赋值环 $O_w$。模型固有且分离，故 Extends 中确有唯一的 $y$。将坐标缩放为整且至少一项为单位，选原来赋值最小的 $X_l$。此模型坐标截面在约化点非零，因而在其开邻域是标架。

对 IsOrder 量化的任一含约化点的开集 $U$，其在 $\operatorname{Spec}O_w$ 的逆像含闭点，故也含泛点。由 Extends 的等式及域扩张不改变概形支点，原 $F$ 点落在 $j^{-1}U$，恰给出定义所需的 $hx$。在该开集上任意处处生成的模型标架与 $X_l$ 于约化点的茎只差单位，拉回后仍为 $O_w^\times$ 的元素。于是其在 $X_j$ 基中的值为 $X_l/X_j$ 乘以单位，全部这样的值均非零。取定义真正使用的 $a=1$，有
$$
 n_w=v_w(X_j)-\min_i v_w(X_i).
$$
[乘性赋值约定](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/RingTheory/DedekindDomain/AdicValuation.lean#L176-L195)正好给 $\operatorname{WithZero.exp}(-n_w)$。存在延拓和至少一个局部标架使这一全称条件非空，再由指数的单射性得 $n_w$ 唯一。因此 ord 的非构造选择确定。这里既不需要在 $a=0$ 时指定阶，也不要求任意泛点标架能延拓为约化点标架。

### 加总与误差

除有限多个有限位外，上式为零，故有限支撑求和无退化。[无穷位重数](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/NumberField/InfinitePlace/Basic.lean#L272-L282)为实位一、复位二。将公式写开，设 $d=[F:\mathbb Q]$，则单个超平面丛的值为
$$
 \frac{1}{d}\left(
 \sum_{w\nmid\infty} (v_w(X_j)-\min_i v_w(X_i))\log Nw
 -\sum_{w\mid\infty}m_w\log\frac{|X_j|_w}{\max_i|X_i|_w}
 \right).
$$
所有无穷嵌入使用同一概形支点及同一 $j$。乘积公式消去全部 $X_j$ 项，余下恰是绝对对数射影高度。两丛之差使有限位阶数相减、无穷位尺度相除，故其公式是两个嵌入高度之差。定义 $h$ 为此差，对全部代数点和任一最小域见证同时有 Weil 的误差常数零。改用通常同一线丛的其他 Weil 高度只增加固定有界项。

## 五　适用范围

把上述见证代入 TV 后再限于有理点，得
$$
 h_{K_W+D}(P)\le N_D^{(1)}(P)+\epsilon h_L(P)+O(1)
$$
于包含边界的真闭集外，恰满足两处应用。该推论不从整数 abc 推出，也不涉及其他有效性、相对版本或未审的论文表述。若不采纳有比较器失败记录的外部解答，可完整保留 VQ 为前提。本次工作所确认的是固定 TV 形式陈述到所需数学命题的人工语义对应。
