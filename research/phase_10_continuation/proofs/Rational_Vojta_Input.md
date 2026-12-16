# X.87　从一个具体的外部形式陈述到本项目的 VQ

本文件分开三个问题。第一，外部核验者实际检查了什么。第二，**若采纳该指定版本的外部形式定理**，其目标是否给出 X.82、X.84 实际需要的经典高度不等式。第三，本项目自己的推论是否已经形式化。第三问的回答为否。

## 可核查的记录

- 固定目标是 [TruncatedVojta.lean 第 281–292 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean#L281-L292) 中的 OAI.NumberTheory.Vojta.truncated_height_inequality，简称 TV。目标文件 SHA-256 为 40579f10fd952a2a24a3642dadcc10ccbeac8b6eb8e855a7f70341d2960b770b。目标用来做比较，自身有占位证明。对应解答模块为 OAI.NumberTheory.Vojta.Main。
- [Sutherland 于 2026-12-12 发布的核验记录](https://math.mit.edu/~drew/vojta/) 指出三个 Vojta 挑战均有一次 lake comparator 失败，**不能**写成全部工具通过。记录给出的首个差异为 IsOrder._proof_3，一个域的局部环类型类命题的不同证明项。证明无关性处理该种差异，比较器停在首个差异，不能据此臆断后面逐常量都完全相同。
- 另一条证据来自 [con-leche 的 olean 比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.olean-compare.log)、[con-leche 导出比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-leche-compare.log) 和 [con-ron 导出比较](https://math.mit.edu/~drew/vojta/logs/TruncatedVojta.con-ron-compare.log)。后两份日志均逐名确认 TV 由解答证明。核验页另报告默认及 paranoid 内核重放通过，公理列表为 propext、Classical.choice、Quot.sound。本项目核查的是公开记录及目标内容，没有独立构建整个解答。
- 下面只在数学意义上给出 **TV ⇒ VQ**。不从整数 abc 推出它，不把外部验证者未审的非形式论文自动视为已审，也不以本项目的人工对照取代独立 Lean 重放。采用更保守的接受标准时可在任何一处保留 VQ 为假设。

## 用定义构造实例

在特征零取 $K=\mathbb Q,\ r=1$。令 $W$ 为光滑射影几何整簇，$D$ 为约化简单正规交叉除子，亦可为空，取 $A$ 为固定很充足线丛。定义均对应[同一目标文件](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean)。

1. **几何对象（第 31–148 行）。** 光滑、固有、整均成立。取 $D$ 的理想层。在每一正则局部环，方程为一组正则参数中若干个互异者的积乘单位，故取恒等 étale 图满足 Crossing 和 HasNormalCrossings；空除子取空积。在所用 SNC 模型上各分支为光滑的有理定义除子。若只在几何上分支，则可另取相应 étale 图。Big 要求无穷多个幂的全局截面维数至少为常数乘维数次幂，直接由 Hilbert 多项式。光滑态射的相对微分层代表导子函子且有固定秩，最高外幂给典范线丛，外幂由交替映射的泛性质刻画。LineOf 由有效 Cartier 除子的标准截面实现，反过来该局部非零因子截面给出同一除子，线丛必同构于 $\mathcal O(D)$。故 IsLogCanonicalBundle 有实例且其任一选择都同构于 $\omega_W(D)$。非构造的选择符号没有留下空前提。
2. **点域和截断（第 152–204 行）。** 对有理点，最小定义域为 $\mathbb Q$，存在自然的 FieldOfDefinition，最小域由定义中的包含关系唯一给出。对任意代数点，两组最小域表示互相包含，在同一代数闭包内相同，域点由忠实平坦下降唯一，故下方高度计算适用于所有这种表示。这里有理点的正规化对数判别式为 0。去掉有限坏素数后取射影模型，整环即相应的 $\mathbb Z[1/S]$，泛纤维同构给 CountingModel。Good 正好删掉这些坏位。固有与分离给 DVR 延拓存在且唯一，Hit 等价于约化落在边界的闭包。点不在边界时这种素数有限，故 finsum 是通常的有限和。次数一时恰为每个素数计一次 $\log p$。本项目 X.82 的整点组在好位没有此接触，X.84 取空边界。
3. **Weil 的见证（第 206–275 行）。** 这里必须对全部代数点给出高度，不能只在有理点上指定。任一所需的线丛 $L$ 可写成两很充足线丛之差，取足够高的固定很充足扭曲即可。使用两相应嵌入的联合图在两个射影空间乘积的 $\mathbb Z$ 模型中的闭包，取两超平面丛之差作为延拓，得到 Model。先看一个射影超平面丛。在每个 Zariski 点的茎上任取一个不消失的坐标截面 $X_j$ 做基（如首个），这给 StalkCoordinates。对复值点取该基的尺度 $|X_j|/\max |X_i|$，正且共轭不变。任意局部标架乘这个尺度的坐标绝对值正是该标架的通常连续最大范数度量。在左右两张无零坐标图上由同一个截面变换律相合，故即使基的选择随茎改变，所要求的连续性仍成立。仿射图上的复点拓扑按所有正则函数逐点取值定义，以上表达在坐标非零的各图上是连续函数的商，分母处处正。两丛之差取尺度之比。
4. **核算符号。** 对定义域 $F$ 的任一有限位 $w$，取值向量为 $X_i$，正规化离散赋值 $v_w$。在完备赋值环上用一项最小赋值坐标 $X_l$ 作模型标架。定义中对 $a=1$，所取商为 $X_j/X_l$，因标架在 $X_j$ 基中的值为 $X_l/X_j$。这给 IsOrder 所需整数 $v_w(X_j)-\min_i v_w(X_i)$。换任何模型标架只乘单位，故存在且唯一；先在约化点选标架，含该闭点的开集也含此 DVR 的泛点，故定义所需的 hx 存在。无穷处公式减去 $\log(|X_j|/\max_i|X_i|)$，带实复重数。两部分相加以乘积公式消掉 $X_j$，再除以 $[F:\mathbb Q]$，恰是绝对对数射影高度。两丛取差相同。因而 Weil 的统一误差可取零，以后更换通常 Weil 高度只损 $O(1)$。此计算也说明顺序没有把高度符号倒置。
5. 由 TV 得固定真闭集及上述高度的常数。取有理点即得所用的 VQ。若改用充足线丛，在 $\epsilon$ 中除以取很充足幂的次数即可。

**结论的层次。** 后续只需 TV 的这一实例。在接受所列正式陈述的外部证明时，X.82–86 以它为外部定理。若要求所有比较器通过，或要求本地复现形式化与人工数学语义的桥接，则仍按 VQ 条件结论使用。这里不主张由 X.87 已自动审定 X.13、X.53 的全部不同前提。
