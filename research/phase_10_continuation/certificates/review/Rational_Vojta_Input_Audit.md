# R62　X.87 对固定外部形式陈述的独立审查

**判定。** 指定版本的 TV 蕴含 X.82、X.84 所用的经典 VQ 实例。此为语义推导。下面的外部证据核查只对固定目标文件、MIT 状态页和日志进行，没有执行外部代码，也没有重建 Lean 解答。原稿有可直接修复的目标行号错位。

## 1. 目标定位与 MIT 核验状态

- 固定 commit 为 0a7d702ba75db81ba09de7600adeefcd637588c1。直接读取 GitHub raw 字节计算得到 SHA-256 为 40579f10fd952a2a24a3642dadcc10ccbeac8b6eb8e855a7f70341d2960b770b，与 MIT 清单一致。按 raw 物理行号，定理在 **281–292**，251–262 行是有限位的 IsOrder。几何定义为 31–148，点域和截断为 152–204，高度模型及 Weil 为 206–275。外部目标链接应据此修正。 [固定文件 TV](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean#L281-L292) [MIT 目标哈希清单](https://math.mit.edu/~drew/vojta/logs/challenge-files.sha256)
- MIT 状态页明确列 TruncatedVojta 的八项通过及官方 lake comparator v4.36.0 一项失败。首差是 IsOrder._proof_3，两个证明项所证的局部环命题相同，且是 Prop。报告明说该工具遇首差即停，另以按陈述比较的工具取得通过。两个导出比较日志都逐名确认 TV，olean 比较也有通过记录。默认和 paranoid 内核重放通过及标准三项公理是外部记录中的结论。MIT 核验范围是目标陈述所说的数学命题，其页面将论文语义另列。 [MIT 核验状态](https://math.mit.edu/~drew/vojta/) [con-leche 导出日志](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-leche-compare.log) [con-ron 导出日志](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-ron-compare.log) [olean 比较日志](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.olean-compare.log)

## 2. 几何见证、正规交叉与非构造选择

- 取 $K=\mathbb Q$ 及 $r=1$，光滑射影几何整 $W/\mathbb Q$ 满足 Smooth、IsProper 和 IsIntegral。很充足线丛满足 IsLine，Hilbert 多项式给 Big 所需的无限多 $n$ 和固定自然数比较常数。若 $\dim W=0$，$n^0=1$ 也兼容。
- 对 SNC 有效约化除子，取对应理想层。任一正则局部环中相交分支的方程扩充为正则参数系，取恒等 étale 图即可。正则参数系 of length Krull dimension 的元素互异，分支只能选其中不同下标。离边界处包括空除子，单位理想由空积生成。若使用的是在几何点的普通 normal crossings，直接取使其各支成为参数的 étale 图，TV 只要求 HasNormalCrossings。X.82 的 SNC 簇和 X.84 的空边界已有所需情形。
- $\Omega^1_{W/\mathbb Q}$ 的代表导子泛性质、固定秩和最高外幂满足 Canonical。外幂的定义对所有开集自然，给通常的外幂层。有效 Cartier 除子的标准截面给 LineOf；反向给出的截面在各茎生成相同主理想且为非零因子，由此确定同一有效 Cartier 除子，所以线丛同构于 $\mathcal O_W(D)$。因此存在 IsLogCanonicalBundle 见证，并且 Classical.epsilon 任选的线丛与 $\omega_W(D)$ 同构。在 Weil 模型中的 ident 可把同构一起传入。非构造选择的另一个使用点 ord 仅在下面给出唯一见证后使用。

## 3. 截断和点域

- CountingModel 与用于高度的 Model 是彼此独立的量词。前者取 VQ 所用的固定射影模型，有限坏位 $S_0$ 删去后定义在 $\mathbb Z[1/S_0]$ 上。钉死的 Mathlib 中 Set.integer 恰是在 $S_0$ 外赋值非负，故在 $\mathbb Q$ 得这个环。Good 排除 $S_0$；若模型的边界另有额外竖直支，可将相应有限多个素数删去，使闭包与使用的边界吻合。 [Mathlib 的 S 整数定义](https://raw.githubusercontent.com/leanprover-community/mathlib4/d13f23b7/Mathlib/RingTheory/DedekindDomain/SInteger.lean)
- Hit 使用未完备的离散赋值环，proper 给延拓，separated 给唯一性，闭点条件正是落入边界闭包。一个在泛纤维避开边界的点在基的稠密开上可展开并继续避开边界，因此只剩有限个可能命中的素数。在 $\mathbb Q$ 上每个好 $p$ 命中计 $\log p$ 一次，正规化因子为一。有理点嵌入代数闭包，FieldOfDefinition 可取 $\mathbb Q$，对数判别式为零。
- Weil 的见证量词还覆盖全部代数点和其所有最小点域表示。可在固定射影嵌入选一个非零坐标规范化所有坐标，域由这些比值生成。点在该域下降，且这个域包含在任何另一下降域内。两个 FieldOfDefinition 见证通过最小性给同一中间域，点下降也因扩域忠实而唯一。以下高度计算直接对任一 P.desc 成立。

## 4. Weil 见证的连续性与有限位符号

- 对任一线丛 $L$，固定两很充足线丛 $L_+,L_-$ 及 $L\simeq L_+\otimes L_-^{-1}$。两嵌入的联合像在两射影空间乘积中取 $\mathbb Z$ 上的概形闭包。此为 proper 模型，其泛纤维通过闭嵌入等于原簇。两个超平面线丛的拉回及其比延拓到整个模型。此处的 Model 要求对全部有限位的模型，这个构造无需仅在好位指定度量。
- 对一个超平面丛，在每个概形点的茎任选非消失坐标截面 $X_j$ 为基。复点尺度是 $|X_j|/\max_i |X_i|$；它为正且对复共轭不变。复共轭保持底层概形点，故使用相同的茎基。在任意仿射开图内，继续用若干非消失坐标的主开图覆盖。任意局部标架的范数在其中是某个正则函数模长乘通常的连续最大范数度量，正则函数取值在环同态逐点拓扑下连续，局部比值只在分母非零处取。换坐标图时两个式子相等，所以茎基的逐点选择不要求自身连续。对 $L_+\otimes L_-^{-1}$ 以两尺度之比给同样性质。
- 在有限位 $w$ 的完备整环中，若 $X_l$ 为最小赋值坐标，整个模型截面的约化点在图 $X_l\ne0$，普通超平面模型的 $X_l$ 在该图是格子的整标架。在 $X_j$ 茎基中，它的值为 $X_l/X_j$。IsOrder 规定对 $a=1$ 将 1 除以此值，因此正规化的加性阶为 $v_w(X_j)-\min_i v_w(X_i)$。任何其它覆盖约化点的整标架只差一个完备整环单位。proper 给延拓存在，故整标架存在且唯一确定这个整数；公式中的 Classical.epsilon 选到该整数。任何含约化点的开集也含延拓的泛点，保证目标所需 hx 存在。该符号与 Mathlib 的均匀元乘性值 $\exp(-1)$ 相符。 [Mathlib 的 adic valuation 归一化](https://raw.githubusercontent.com/leanprover-community/mathlib4/d13f23b7/Mathlib/RingTheory/DedekindDomain/AdicValuation.lean)
- 代数点的有限位贡献只有有限多个非零。无穷位取负的对数尺度，乘实复重数，给 $\log(\max_i|X_i|/|X_j|)$。两种贡献相加，乘积公式消掉同一个选定坐标 $X_j$，并除以 $[F:\mathbb Q]$ 后恰是绝对对数射影高度。例如 $[2:3]$ 用 $X_j=2$ 时，有限位给 $\log 2$，实位给 $\log(3/2)$，总和为 $\log 3$。比线丛对两标准高度取差，Weil 中的统一误差可取零。通常 Weil 高度与该选择相差有界，转移到稿件用的高度只调整常数。
- TV 给定同一模型与 $\epsilon$ 后先选真闭集，再对给定高度选常数。这足以覆盖项目所用量词。若从很充足换为充足 $L$，取很充足幂 $L^{\otimes n}$，TV 参数取 $\epsilon/n$，使用 $h_{L^{\otimes n}}=n h_L+O(1)$。对 X.82 的整点组，正规交叉边界在好位没有计数贡献。X.84 的空边界在所有位均无贡献。

可据此将 X.82–86 的 VQ 输入在接受该固定 TV 的外部证明时指向具体定理。X.87 的人工语义桥、历史低次曲线输入和计数推论仍分别具有各自的核查范围。
