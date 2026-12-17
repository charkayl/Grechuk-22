# 第十三阶段数学签核

**未达到 S、S+ 或 A+。** 无发散下界、有限性证明、Zariski 稠密证明或真实线性渐近。以下评级为项目内阶段判断，未宣称文献首创。

|项目|评级与状态|直接贡献|
|---|---|---|
|[XIII.1–2](Independent_Tangent_Parameters.md)|B · 无条件，经独立审查|固定种子的独立两参数映射次数、分母、退化、投影 $O_\epsilon(T^{2+\epsilon})$ 及回整证书|
|[XIII.3](Independent_Tangent_Parameters.md)|A · 无条件，模 13 计算辅助，经独立重放|任意整数种子相对极小曲面 $\chi=4,\ K\sim2F$，零截面补集对数一般型，排除有理曲面支配|
|XIII.4|A · 条件，经独立审查|VQ 下固定种子整像非稠密，低高度变化种子的壳计数 $O_\epsilon(T^{1/2+\delta+\epsilon})$，另用 VI.7、X.85|
|[XIII.5–6](Fixed_Target_Counting.md)|A · 无条件，证明及有理插值证书交叉检查|固定目标完整主弧的局部绝对矩指数及实际逐频率质量的匹配下界。原始余弧仍未控制|
|[XIII.7](Singular_Series.md)|B · 无条件，计算辅助，两种数值路线|无穷奇异级数和自然实密度的积落在 $(5.8648180689,5.8648182580)$。作为 N 的系数仍属启发式|
|[XIII.8](agent_analytic/HardTail.md)|B · 无条件|大公因子子和有真正跨模数抵消，硬截断 $\sigma<1/4$，光滑版本 $\sigma<1/3$|
|[XIII.9](Reweighted_Arcs.md)、[XIII.11](Dual_Arcs.md)|A · 无条件的变权估计，含独立反审|以趋于 1 的正实权保持零频并消掉主要非零对偶列。达 $Q=T^{4+\delta},\ 0<\delta<2/73$。未证明可撤权|
|[XIII.10](Multiplier_Test.md)|B · 无条件|单频范围内真解对相应正主项的贡献为 $o(1)$，实际假水平的正权有下界|
|[枚举](Numerical_Experiments.md)|C · 计算证据|$N(80)=455,\ N(160)\ge569$。可独立回代见证，完整盒另依赖分块程序|

历史 [XII.5 与 VI.7](agent_geo/VI7_Audit.md) 的超平方根稠密判据继续使用。撤去 VQ 时撤回 XIII.4，保留 XIII.1–3、计数估计及显式真点。撤去 VI.7 时相应平方根指数均需重估。代理目录中新稿若未列入本表，按待核处理。

## 第二次签核补充

**XIII.12，A 级，无条件的方法边界。** [全频正插值](Full_Frequency_Test.md) 对 $Q\le T^{4-\epsilon}$ 的任意有界主弧乘子，在实支集对应的一整段非零整数差上施加 Fourier 实部非正的条件，证明乘子积分实部上界小于任意固定负幂乘乘子范数。归一化后乘子范数为多项式级的这类下逼近，无法给出真解的固定正常数下界。[局部估计](agent_analytic/FullLocal.md) 与 [逆矩阵及挖零](agent_geo/Inverse_Review.md) 经分工推导和交叉反审。推广的额外例外集数量见原稿 §8。未断言仅限制已知可达 n 时亦有该障碍。实际真解的有限性、无限性仍未判定。

## 第三次签核补充

- [XIII.13](Free_Chords.md) 暂评 A，无条件。固定任意整数起点，两条独立有理无穷方向弦，经有理中间点取整终点，$|y_Q|\le T^3$，两步均改 x 且不返回起点。路径数对通常种子为 $O_{P,\epsilon}(T^{2/3+\epsilon})$，对两个重根种子为 $O_\epsilon(T^{9/11+\epsilon})$。不排除无限。独立一侧核验分母、Roth、结果式、单位群、分歧和行列式。另有 [混合线性笔](agent_geo/Linear_Pencils.md) 的秩与固定方向限制，暂评 B。
- [XIII.14](agent_analytic/Coprime.md) 暂评 B，固定右端、互素对偶频率的部分原始跨分母抵消。对一批先验固定的分母，其逐项绝对值远大于 T，合并后为 $o(T)$。没有对余下模数求和。

## 第四次签核补充

- [XIII.15](Quartic_Target.md) 暂评 A，无条件。固定 E 模 $p^4$，物理小平移命中可强制原等式。完整周期二阶矩及共同大平移方差均已证明并独立审查。平均窗口比真点所需范围大。
- [XIII.16](agent_analytic/QuarticTangents.md) 暂评 A，无条件。全素数、原目标、方向内保号。低幂高度的全部本原方向上，扣除两项明确的切向投影后，总误差较 $P^{1/3}/\log P$ 省固定幂。[三次与四次式的小代表](agent_analytic/QuarticRoots.md) 分别有 $P^{1-1/36+\epsilon}$ 和 $P^{1-1/80+\epsilon}$ 界，系数与实窗口常数按多项式支付。[轴向三次退化](agent_analytic/QuarticDegenerate.md) 单独处理。尚未覆盖全部方向。
- [XIII.17](Centre_Packets.md) 暂评 B。模 p 的两个整切点剩余类在窗口内无真点，各自的高方向强制负主项。一般移动中心界 $n\ll H^{24}$ 用 [模归约](agent_geo/Elliptic_Modular_Lifts.md) 的二次式。高方向分组的反审情况见独立审核。

## 第五次签核补充

- [XIII.18](Boundary_Pencils.md) 暂评 A，无条件。所有基线碰无穷边界的有理平面笔，每一截面在原仿射曲面上的整点有限。证明用 Picard 群、Siegel 定理和显式算术，未用 VI.7 的低次数表。
- [XIII.19](agent_analytic/Pencil_PF.md) 暂评 B，无条件。其余笔若有截面含无穷整点，射影次数至多 30。已列出有限重数组，基线还可变化。
- [XIII.20](Multisection_Bound.md) 暂评 A，无条件。基线不碰尖点边界三次曲线时，任意水平曲线满足 $H.\Gamma\le37r+6g-6+3k$，允许分歧和碰到奇异纤维奇点。仅在应用于有无穷整点的曲线时使用 Siegel。
- 以上都不控制按基线、曲线或 r 作无限并集。其余代理稿中 Hesse、Heron 分解和模数提升的扩展按待核保留。

## 第六次签核补充

- [XIII.21](Multisection_Bound.md) 暂评 B，无条件。将 $37r+6g-6+3k$ 推广到碰边界的平面笔。结合 XIII.20，原曲面上含无穷整点的曲线对每个非常值复线性投影都满足相对次数界。
- [XIII.22](All_Pencil_Sections.md) 暂评 A，无条件、计算辅助，双重反审和另写程序重算。**所有有理平面笔的每个截面都只有有限多个整点。** 消除无穷多个潜在截面族，允许基线变化，不要求任何预设的次数或基点类型。没有对无限并集给总量上界。不能由此推出 Zariski 稠密、有限或无限。

## 第七次签核补充

- [XIII.23](Divisor_Transfer.md) 暂评 A，无条件、已独立核对。任意足够粗的初始因子可在几乎所有 n 上变为许多指定单位类的因子，且定量避开小次数关系。筛选后的任意无界真命中必稠密。
- [XIII.24](Rough_Square_Test.md) 暂评 A，无条件的候选下界。见 [同余扩展](agent_analytic/Irving_AP.md) 与 [主代理反审](HB_Audit.md)。可同时要求所有 $p\le c\log X,\ c<1/321$ 的局部单位平方和指定无理增长指数，仍有 $X^{1-o(1)}$ 个不同 n。附加一处非平方还可保持同量级。原目标的相位检验只证明了平移平均估计。
- [XIII.25](agent_geo/Branch_Centres.md) 暂评 B，无条件，含多项式结果式的精确重算。移动分支点回整充要条件及种子控制的结果式。数值样本另评 C。
- [XIII.26](Branch_Isolation.md) 暂评 A，无条件、已独立核对。每端独立受限，任一非平凡整邻点迫使原点的 $|x|+|z|$ 至多为 $1+|y|$ 乘对数幂。固定原点时对全高度邻点计数。不能用于任意曲面中心。
- 所有涉及 $V-U$ 的整数平方无界下界仍为开放命题。稿件 Irving_Phase 等未列入本次签核。

## 第八次签核补充

- [XIII.27](agent_analytic/Irving_Cubic.md) 暂评 B，无条件的近似计数。两支在指定粗范数因子上分别达到实际平方根误差 $X^{-.001},X^{-1/16}$。一般内部指数 $1+\lambda$ 的第二支须保留 $M\le\min(X^{.005},X^{\lambda-\epsilon_0})$。[反审](agent_geo/Irving_Cubic_Review.md) 找到模数漏洞，正文已收缩。可指定误差符号并避开零，不能推出真平方。

- [XIII.28](Coupled_Sieve.md) 暂评 A，无条件。$X^{1-o(1)}$ 个不同 n 可同时使 $n^3+2=uv$ 无平方因子，$u,v/2,v-u$ 均无小素因子，并在两个实际整除 u 和 v 的不同大素数处分别指定差的平方符号。只在合并所有允许类后删大平方异常。[独立复核](agent_geo/Coupled_Sieve_Review.md)。
- [XIII.29](Simultaneous_Transfer.md) 暂评 A，无条件。任意 $0<\nu<1/2,\ Z=(\log X)^\nu$，对 $X^{1-o(1)}$ 个不同 n 各得一组互素因子对，在每个强制位为局部单位平方，同时实际平方根的低频至 $e^Z$ 归一化和至多 $e^{-Z}$，有至少 $e^Z$ 个试验距离整数小于 $e^{-Z}$。这个版本保证 $f/D^2$ 无平方因子，f 本身有指定平方因子。已独立反审。[原分组法](agent_analytic/Irving_Transfer.md) 中的初版会强制全假，保留为反例。
- 以上结论均未给真实整数解的无界下界。

## 第九次签核补充

- [XIII.30](agent_analytic/Irving_High.md) 暂评 B。真实相位按 d 归一后，可保留 XIII.29 的各条件并在每个已选 $n,u$ 上使全部 $d\mid D$ 中至多一个是真平方。任意高频区间上的二次和四次矩仍允许零次命中。另有 [特定生成元盒的平方筛](agent_geo/Irving_High_Review.md)，给该盒真点 $O_\epsilon(X^{.9945+\epsilon})$ 上界。故 XIII.29 可在删去整个盒内的真命中后保持原下界，毋须再施加人为非平方素位。
- [XIII.31](agent_analytic/Gamma_Cover.md) 暂评 A。$R=\lfloor A^{.0001}\rfloor$ 个三次域乘子的中心化方差为 $O(A^3R)$。容许两个分解中的素数重叠，整盒内任意子集也可用绝对例外数。
- [XIII.32](Transition_Square_Sieve.md) 暂评 A。全体符号下 $X\le|x|\le2X,\ \min(|z|,|z+y^2|)\le X^{1+10^{-7}}$ 的原式整点为 $O(X^{1-10^{-8}})$。无需预设任何因子粗度或辅助分解。只覆盖部分区域。[独立反审](agent_geo/Transition_Square_Sieve_Review.md) 已核过扩大求和集和 Poisson 步长。
- [XIII.33](agent_analytic/Cubic_Weyl.md) 暂评 A。所有 $U<u\le V\le2U$ 上的 $n^3+2\equiv0\bmod u$ 根，一维非零频率至 $U^{.01}$ 的总 Weyl 和为 $O(U^{1-1/60000})$。二维延伸 $(n,n^2)/u$ 见 §§9–10。无条件推导，经主审逐项核验，一维另经独立反审。未主张文献优先权，亦未覆盖仅取素数模的和。

## 第十次签核补充

- XIII.33 的二维与主项已由 [独立审查](agent_geo/Cubic_Weyl_Review.md) 核准。上述审查 §7 的周期权引理是下面的新输入。另 [三维乘子](agent_analytic/Gamma_Three.md) 与 [独立核对](agent_geo/Gamma_Three_Review.md) 给出 $G\asymp A^{.021}$ 下的 $O(A^3G)$ 方差。
- [XIII.34](agent_analytic/Strong_Weyl.md) 暂评 A。全整数模数的二维 Weyl 和在 $0<\max|h_i|\le U^{.1}$ 上为 $O(U^{1-.0035})$，区域矩形面积 $w\ge U^{-2/321}$ 时在完整倍区间有统一渐近。非素数模与素数模没有混用。
- [XIII.35](Full_Triple_Distribution.md) 暂评 A，无条件。对 $A^3=U,\ A^{3-.0187}\le X\le2A^3,\ m\le A^{.0003},\ (m,6)=1$，加光滑 n 权后，真实分解 $n^3+2=uv,\ U<u\le V_0\le2U$ 在模 m 的所有允许三元组上均匀，任意模值至多 1 的测试函数误差 $O_\psi(X A^{-.001})$。XIII.32 的因子范围随之扩至 $X^{1+2/321}$。经两条辅助线程复核，仍没有原题解数下界。

## 第十一次签核补充

- XIII.36 暂评 B，无条件。[删除真实平方](agent_analytic/Triple_NoSquares.md) 与 [坏素数提升](agent_analytic/Triple_Ramified.md) 证明即使删除全部 $|v-u|$ 是平方的分解，XIII.35 原误差与主项均不变。对 $m\le A^{.0005}$，指定任意一个可提升的光滑四元组（含 y 的剩余类），仍有 $\gg X m^{-2-\epsilon}$ 个这样的非平方分解，须取正质量的固定光滑权及足够长的因子区间。2、3 处完整局部平方率分别为 $7/36,13/32$，平方根平均数各为 1。
- XIII.37 暂评 B，无条件。[小行列式计数](agent_geo/Small_Determinant.md) 对 $1\le |k|\le K\le X$ 的任意三次域矩阵表示合计给 $O_\epsilon(X^{1/3+\epsilon}K^{5/3+\epsilon})$，未要求平方。常数可能无效。不能保证每个真实解有小行列式。
- XIII.38 暂评 A，无条件。[光滑边界逼近定理](Moving_Direction.md) 对 $Y=|y|,\ L=\log Y,\ b=\log\max(2,|h|,k)\le cL$，一致有 $|x/y-h/k|\ge Y^{-1/3}\exp(-CL^{5/6}b^{1/6})$，允许移动方向。已有两份反审，进一步估高另列。没有覆盖一般尖点的自然尺度。
- XIII.39 暂评 A，无条件。[截断除子和](agent_analytic/Divisor_975.md) 给出 $1\le T\le X^{1+2/321}$ 的主项及 $O(X^{1-.00018})$ 误差，全正因子数之和除以 $X\log X$ 的下极限至少为 $(2+4/321)c_K$。余项为未计的中央因子对。不是全除子渐近，也未解决原式。

XIII.38 进一步用 [分层消元](agent_analytic/Moving_Review.md) 把负指数内的 $L^{5/6}b^{1/6}$ 换成 $L^{3/4}(b+\log(2L))^{1/4}$。这是同一定理的强化，未另评级。

## 第十二次签核补充

- XIII.40 暂评 A，无条件。[独立两切线加权计数](Tangent_Determinant.md) 对每个固定整数投影种子，两个有理斜率任意独立选，真实整终点的有理参数对数为 $O_{\epsilon,\mathrm{seed}}(T^{1+1/\sqrt3+\epsilon})$。允许非整中间态，使用平方条件。低次曲线依赖已核 VI.7。不是全体整点上界。
- 计算 C 级。完整盒 $N(90)=529$，稳定的显式见证给 $N(100)\ge557,\ N(160)\ge629$。见 [实验](Numerical_Experiments.md)。

## 第十三次签核补充

- XIII.41 暂评 A，无条件。[迹与长参数区](Tangent_Trace.md) 给普通投影低次曲线极度限制。对全部固定整数种子，独立两切线真点参数对数上界 $O_\epsilon(T^{11/8+\epsilon})$，在 $1+|t|\ge T^{39/20}$ 中只有 $O(T^{.997})$。长参数部分不可能单独承担线性主项。仍可有无穷个点。
- 更新数值口径与 C13 相同。注意 [辅助三次域构造](agent_analytic/Quartic_Auxiliary.md) 及 [梳形](agent_geo/Log_Comb_Descent.md) 仍未签核。

## 第十四次签核补充

- XIII.42 暂评 A，无条件。[任意次数整值辅助函数](Tangent_Jets.md)。固定整数种子，允许两次独立有理参数。真实整终点参数总数 $O_\epsilon(T^{4/3+\epsilon})$，当 $1+|t|\ge T^{37/20}$ 时 $O(T^{.992})$。对任意普通种子 $a\ne0,2$，任给 $\epsilon>0$ 存在 $\delta>0$，使 $1+|t|\ge T^{2-\delta}$ 的有界投影整终点参数数为 $O_\epsilon(T^\epsilon)$，不需平方。对 $a=0,2$，同尺度 $1+|t|\gg T^2$ 上真实整终点的并集有限。种子固定的条件不可删。[独立反审](agent_geo/Tangent_Determinant_Review.md)。
- XIII.43 暂评 B。[对数切束](agent_geo/Log_Comb_Descent.md) 中 X.89 特例的几何分裂型为 $(3,0)$，而 X.111 选定高次数族的泛型两个分裂度均为正。依赖所列历史几何族与导数输入，未实现到有理数域的平滑。
- XIII.44 暂评 B。[辅助四次曲线](agent_analytic/Quartic_Auxiliary.md) §§1–5。以 $x=0,z=1$ 为种子，在指定有理参数平方族上作一次三点二次插值，唯一新的仿射整输出为 $(-32,\pm9,145)$。已知点的新生成方式，换根亦然。另已定出 $s=2,t=0$ 的退化整像。没有宣称任意迭代保持整性。

## 第十五次签核补充

- XIII.45 暂评 B，无条件。[满秩范数模型](Full_Rank_Norm.md) 给出 X.25 的三阶可逆情形的规范式，排尽 H 几何可约的可能性。包含三条非有理共轭线的并，不假设其不共点。历史的秩二排除还有 X.25 文末不要求双有理生成的补强。
- XIII.46 暂评 B，无条件。[奇异 H](Singular_Norm.md) 以结点或尖点的有理正规化给出接触充要检验。比例情形排尽。若奇点在二次曲线上且 $x=1$，由模 3、模 8 和费马三次定理排除。其余奇点尚未排尽。
- XIII.47 暂评 B。[带标记种子](Seeded_Contact.md) 给出全部四参数及检验，取 $m=n=x=0$ 后两个整数因子方向都无有理参数解，后者为 [计算辅助消元](agent_geo/Rank3_Contact_Review.md) §5。移动位置的十方向有限实验只评 C。
- XIII.48 暂评 B，无条件。[辅助矩阵交换](agent_analytic/Matrix_Exchange.md) 对偶整数 y 给出任意两个仿射有理点能否交换的充要条件、参数唯一性及可迭代性。$y=8$ 可有无限条交换边，同时逼近实处和任意多个素位的整种子，分母最小素因子趋于无穷。没有保持整性，也没有改变 y。

## 第十六次签核补充

- XIII.49 暂评 A，计算辅助，无条件。[公共临界点规范化与消元](Ramified_Seed.md) §§1–4 + [锥顶全排除](Vertex_Exclusion.md)。双端商曲线如满足文中生成和极阶假设，在 $u+v=0$ 上没有同时使 dx、du、dv 消失的有理点。因此 X.34 的接触锥顶不在原射影三次曲面上，投影 r 恰为三次。有限性中间证明可略去。结论未排除无锥顶模型。
- XIII.50 暂评 B，无条件。[四次范数投影](agent_geo/Quartic_Contact_Review.md) 独立恢复 X.34 的接触约束，在接触线为 $U=0$ 时排除全部纤维积。未重复计入 X.34 的共线或锥面结论。
- XIII.51 暂评 B，无条件。[变化 y](agent_analytic/Exchange_Variable.md) 的有理点族可使奇分母尺度至多两个素因子（用 Iwaniec）。[除二覆盖](agent_analytic/Exchange_Halving.md) 亏格九。[固定有限组](agent_analytic/Exchange_Pencils.md) 的交换锚点及其群中有理组合，除有限个整数 y 外都不能给出整数点。未覆盖随 y 任意变化的切点。
- 数值 C。[100 盒](checks/T100/counts.csv) 完整 $N(100)=579$。[160 见证](checks/T100/T160_witness.csv) 仅给 $N(160)\ge681$。

## 第十七次签核补充

- XIII.52 暂评 A，无条件、非有效。[比例接触](Proportional_Contact.md) 在 XIII.50 的假设下，若 $p_1,\ell$ 线性相关，则只有有限多条可能的像曲线。三次和四次映射的分歧表迫使出现一个全偶纤维或两指定临界值。前者由二同源下降排除，后者的参数受一条显式亏格三曲线控制。没有证明所有候选都无法有整种子，也未覆盖 $p_1,\ell$ 线性无关的族。

## 第十八次签核补充

- XIII.53 暂评 B。[剩余参数检验](Residual_Parameter_Check.md) 给出两条六次整数等式、两组素因子限制。另附可复算的乘法高度下界 $H(z)>10416708333$，其中 z 是 XIII.52 §3 的临界参数。界涉及计算，不能直接换为原盒 T。
- XIII.54 暂评 B，无条件的逐模型判定。[反向 Pell 判定](Pell_Inverse.md) 对给定的合格 Q 显式算出双盖、分母和单位轨道，有限判定正规化上有理整种子是否存在。尚无合格输入，且 XIII.52 的有限性没有给出全部输入的有效清单。

## 第十九次签核补充

- **XIII.55 暂评 A，无条件。** [比例接触的 3 进整性障碍](Proportional_Obstruction.md) 在 XIII.50 的生成、双端、极阶和偶交假设下，若 $p_1,\ell$ 线性相关，双盖正规化无映为 3 进整数的 $\mathbb Q_3$ 点。即使允许全部比例模型，像中也没有 $y\ne0$ 的整点。由此终止该分支的整种子搜索。XIII.53 的高度下界和 XIII.54 的逐模型算法仍为正确的中间结果，均不再是排除整种子所需的步骤。

- XIII.56 暂评 B，无条件的固定输入算法。[剩余模型](Remaining_Contact.md) 将 XIII.55 与 X.35 的 $D=0$ 精确对照，给出一般 X.35 输入上的整种子有限判定。依赖单一非退化 Laurent 恒等式，找到合格种子才有 $N(T)\gg\log T$。§3 的 3 进障碍为充分排除条件，尚未覆盖所有线性无关输入。

- XIII.57 暂评 B，计算辅助。[迹与范数的模 9 证书](Trace_Mod9.md) 在 X.35 的 $s=A+C,\ k=AC,\ M,B$ 为 3 进整数，且 $(1+k)^2-s^2$ 为单位的假设下，(38) 迫 $M\equiv1,\ s,k,B,F,e\equiv0\bmod3,\ D\equiv0\bmod9$。若再有给出 3 进整数 x、y 的有理种子，则 $-e(s^2-4k)$ 为 3 进平方，且 $9\mid F$。第三坐标 z 也整时 $27\mid D$。未排除其他系数情形。

- XIII.58 暂评 B，无条件。[系数随模数变化的反例](Moving_Moduli_Seed.md) 对每个 $h\ge1$ 显式给出一组参数，满足 X.35 (39)、XIII.57 与范数及实际原整点约束，(38) 的各项系数模 $3^h$ 全消，却不满足特征零恒等式。只说明不存在对这些输入统一有效的固定 3 进精度检验。

- XIII.59 暂评 B，计算辅助。[迹零消元](Trace_Zero.md) 在 XIII.57 的 3 进整性和单位假设下，若 $s=A+C=0$，则 (38) 不可能恒成立。覆盖任意 $v_3(e)$，无需范数种子。不能删去整性、单位或迹零假设。

- **XIII.60 暂评 A，计算辅助。** [随迹平移的统一排除](Normal_Cone.md) 在 X.35 的双端二次域系数条件下，若 $s=A+C,k=AC,B,M$ 是 3 进整数且 $(1+k)^2-s^2$ 为单位，则 (38) 不可能恒成立。包括迹非零的情形，且无须种子。此结论加强 XIII.59。不涉及非整系数或上述量不是单位的模型，不推出原方程有限性。
