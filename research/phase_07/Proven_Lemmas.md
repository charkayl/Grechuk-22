# 第七阶段定理登记

状态用「证明」表示本轮给出数学证明，依赖已指明的经典定理或项目历史输入。「计算辅助」额外依赖程序穷尽或精确校验。二者均不表示已经发表、经过外部同行评审或 Lean 内核验证。各条完整假设、边界和证明在所链接的正文。

|编号|陈述与限制|证明或依赖|
|---|---|---|
|VII.1|$p=2,3$ 或 2 在模 $p$ 非立方，$H>1$ 对任意合法倍点词前向不变|[整模型除法多项式和赋值](Local_Escape_Regions.md)|
|VII.2|$p\ge5$，三扭、二扭、原点邻域的范数估计。若全部倍数为 $p$ 单位则首尾 $p$ 整强迫全程 $p$ 整|[形式群](Local_Escape_Regions.md)|
|VII.3|$p\ge5$，从 $p$ 整出发，任意素数步路径在 $h>0$ 都有 $h\le2\delta$，且小因子损失受 $B_p,k$ 控制|[逐步归纳](Bad_Prime_Dynamics.md)|
|VII.4|整首尾、$xy\ne0$ 时，$\mathrm h(t)\le\max(3\mathrm h(s),4\mathrm h(s)/3+B+O(1))$|[VII.1–3 与高度](Unbounded_Integral_Dynamics.md)|
|VII.5|对固定有限素集合外皆整的输入输出，固定 $q\ge5$ 素数倍给 $(q^2-13)\mathrm h(s)\le2\mathrm h(t)+O(1)$|[固定集合子空间定理](Unbounded_Integral_Dynamics.md)|
|VII.6 · A|任意指定有限个非零倍数，在 $z,z'$ 纤维任意切换，加变号与 Vieta，有限词任意长、整首尾、逐步仿射有定义且含 $|n|\ge2$，所有这些词访问点并集有限|[VII.1–5 与 V.4 的商式，独立于 VII.7](Unbounded_Integral_Dynamics.md)|
|VII.7|固定复乘曲线、商值有理且 $[n]P\ne O$，$\log^+|R_n(s)|\ll (1+\widehat h(P))\log(2|n|)$|[复乘对数下界](Unbounded_Odd_Multiplication.md)|
|VII.8|跨所有 $z,z'$ 纤维、任意 $|n|\ge2$ 的单步整输入输出合计有限，非扭时倍数有界|[VII.7、V.4](Unbounded_Odd_Multiplication.md)|
|VII.9 · A|VII.6 的结论对所有非零整数倍数同时成立，无需指定有限生成集|[VII.1–7，大小素数分离](All_Multipliers.md)|
|VII.10|2 非平方非立方的素域，$4\le\deg P<p,\deg R=3$ 的商模型，$G$ 至多两奇根且有局部整种子，首次约化保次数|[最外根](Sign_Quotient.md)|
|VII.11|变号保持的亏格零 (5,6,3) 双极点像无 13 进有理整种子|[计算辅助，VII.10 和两份枚举](Sign_Quotient.md)|
|VII.12|离散赋值环整模型的反变切空间为零时不动点提升。群阶可逆时可逐层消去光滑源换参|[首差与平均](General_Symmetry_Lifting.md)|
|VII.13|指定反射或反转、反辛作用、给定极阶及分歧条件下反变核仅来自源向量场|[留数二形式](General_Symmetry_Lifting.md)|
|VII.14|剩余特征大于三，$\|x\|^3=\|y\|^4>1$ 且一侧严格小于，$y$ 初式不能为单项式|[Fermat 三次](Cross_Degree_Obstruction.md)|
|VII.15|外端 $z$ 满 $3m$ 阶，$x$ 实际 $a>2m$ 阶且边界整，则 $x$ 首项为单位|[任意次数，根盘与奇根数](Cross_Degree_Obstruction.md)|
|VII.16|指定的两类分裂残型、单一三阶特征及满阶对端不能提升|[初式和切向，含二阶平移](Split_Degeneration.md)|
|VII.17|有理局部整种子的 (5,6,3) 模型在 13 或 19 必落入四类剩余模型|[首次约化与极点分离](Polar_Reduction.md)|
|VII.18|分离前首约化 $z$ 六次而 $x$ 四次不可能|[VII.15 与圆锥](Polar_Reduction.md)|
|VII.19–20|模 19 分离前 $z$ 三次时，$x$ 七次及二次均不能来自指定特征零模型|[盘内根数和低亏格分歧](Last_Two_Disks.md)|
|VII.21 · B|无任意高度的 $\mathbb Q_{19}$ 双极点 (5,6,3) 参数给 19 进整种子，因此该十二次型整点有限|[计算辅助，VII.15、17–20，有限域 Picard 与七张表](Degree12_Effective_Enumeration.md)|
|VII.22|零迹 (4,2,6) 型的范数分解各端阶 $6,\le4$，$b$ 阶至多二时后者至多二|[V.14 及恒等式](Degree12_Remaining_Types.md)|
|VII.23|单极 (10,12,6) 在 19 处、次数箱 $(\le10,\le12,\le6)$ 的非常数多项式在 13 处无有理整种子|[计算辅助，模 13、19 的多项式表](Degree12_Remaining_Types.md)|
|VII.24|固定 $x$ 时任意一次整到整的非平凡倍点（可加二扭），有公因子下界，所有允许的 $x$ 零密度。另列 abc 条件推论|[固定四次扭曲和 Hooley](Global_Integral_Points.md)|
|VII.25|可局部离开再回整的任意倍点词至少三步，5 处达到|[手证与独立复算](Integral_Orbit_Candidates.md)|

VII.9 只允许两个指定椭圆纤维上的倍点及两对称。VII.21 是一个极阶型的局部不可提升定理。无一条给全曲面整数点的有限性或无限性。
