# 反向审查记录

以下记录项目内部 AI 独立复算和论证审查的范围。未经过外部同行评审或整篇形式化验证。

|范围|反向检查与结论|
|---|---|
|继承与 VI.7|[模 7、13 逐项重放及 Picard 核对](agent_geo/VI7_Audit.md) 处理单端 $\deg x\ge8$ 的全部所需子程序。主代理复查有限域因子分拆、27 线轨道、次数提升、反变方向及两端计数。未依赖整个 VI.8。结论保留计算辅助标记。|
|XII.1、4、5|[窗口重查](agent_analytic/WindowReview.md)，[原固定规则](../phase_12/proofs/Two_Tangents.md)，[非稠密推论](agent_geo/VI7_Audit.md)。检查了正偏移、固定有理函数与可独立参数间的量词差别、分母有界与轨道数。固定规则的低阶筛沿用 XII 证书，未将其中全部历史程序再作独立实现。|
|两次独立切线|[几何审查](agent_geo/Weierstrass_Review.md) 独立导出六次映射、有限坏纤维排除、模 13 极小性和投影计数。[移动种子](agent_geo/Moving_and_Scan_Review.md) 检查伴随、向总空间延拓、VQ 截断、整子态公因子。|
|局部常数|[实密度与截断](agent_analytic/DensityAudit.md)、[Artin 导子](agent_analytic/ArtinLocal.md)、[第二种 Bessel 算法](agent_geo/Singular_Review.md) 和 [主证明](Singular_Series.md) 的归一化与外包区间相容。实积分共用有理 Simpson 界。|
|主弧与频率|[矩](agent_analytic/FourierMoments.md) 和 [行列式](agent_analytic/DeterminantLimit.md) 由解析代理主推。主代理核对三阶伪反射、Lie 代数、最高权差 12、Gauss 提升、角特征和一致性。主代理 [XIII.6](Minor_Arc_Analysis.md) 的互素平移、短差分、分裂素数的正宽度指数段由另一代理反查，独立得同一小因子 Euler 补偿。|
|变权公式|[反审](agent_geo/Reweighted_Review.md) 核对局部 Gram、共轭实权、CRT、逆矩阵、余模与实际假水平。双频版另按两频符号分别列出，保留被平方和立方模数消掉的零列。|
|精确计数|[源码核验与小块复算](agent_geo/Moving_and_Scan_Review.md) 加外部 PARI 公共表差集。旧表、区块边界、筛余计数、每一真解均由 Python 复算。未另用第二种分解器穷尽整个 80 盒。|

待审或探索稿以 [签核](Mathematical_Signoff.md) 的状态为准。

## 全频正插值

新证明的变量 $n=F-2$ 正负均允许。对 x、z 做到任意次衰减后，仍保留 y 的非零频率。检查覆盖了 2、3 的平移例外、原始 Fourier 分母、平方后分母的乘积上限、逆矩阵对所有成本的常数依赖以及测试求和的 $T^{-1}$ 因子。[FullLocal](agent_analytic/FullLocal.md) 给素幂界，[Inverse Review](agent_geo/Inverse_Review.md) 给有限维逆与目标点消去。反审发现全群分母可能比任意固定幂大，不能把 $C^{\omega(d)}$ 无条件写成 $T^{o(1)}$。正文已把 S 的全局权指数由 $\alpha_0$ 降至 $(s+\alpha_0)/2$，保留严格正的余量。低分母压缩逆不受这一修订影响。

## 自由弦与跨模数

原曲面二步自由弦由主代理提出分母约束及估计，review 独立推导大根归一化，并反审 §4–5。特别核对固定 $K=km^3$ 后的复圆盘与参数无关，s 的三个非零分支不能落入次数至多二的恒等关系。第二种端点检查保留未除因子的退化候选，最终因子分解仍用同一数学库。混合线性笔的秩由主代理复核数域轨道、特殊纤维和零截面的商。

跨模数子族由 literature 推导。主代理复核 C4 所选分裂素数的倒数和、各因子尺度互异、C6 的平移与缩放、C7 区间长度、Cauchy 后的稀疏度幂。$D=1$ 仅给较强相对节省，$D>1$ 的稀疏族才取得绝对 $o(T)$。

## 四次幂模数

- [物理空间](agent_geo/PhysicalMoment.md) 和 [共同平移](agent_geo/JointShift_Review.md) 分别反审 XIII.15，核对了四重接触不可能、模二次幂第一次提升必要条件、不同素数的间距以及截断中 p 倍频率的损失。
- [小代表反审](agent_geo/QuarticRoots_Review.md) 由 review 独立核对另一代理的数域短向量、Taylor 行列式、厚盒与薄盒。主代理另以分数精确重算权和。删除 $|a|$ 下界后的 (A5) 改写用两个共享标量，不再除以 a。主代理核对了截距判别式和二进分解、两轴和 $p\mid d$ 后的补零处理、改变权支集时恰好出现两个整数截距。后者的外部分类采用 [Andrica–Ţurcaş 定理 2.3](https://www.cs.ubbcluj.ro/journal/studia-mathematica/journal/article/download/602/pdf#page=3)。
- [精确复算](scripts/quartic_checks.py) 重放有理倍点 34、44，两个真点都成立，另检验数值判别式恒等式和 Taylor 权。模提升稿的最后一条判别式归一化已补明先将整式除以 16。

## 第五轮

[XIII.17 负项反审](agent_geo/CentrePackets_Review.md) 已核验。XIII.18 见 [全局复核](agent_geo/Boundary_Review.md)、[垂直笔](agent_geo/Vertical_Pencil.md)、[Geiser 模计算](agent_analytic/GeiserCheck.md)。XIII.19 由解析代理执笔，主代理回查 [原文定理 7.1](https://arxiv.org/pdf/2002.01906#page=19) 与 §8.7，复算次数和重数枚举。XIII.20 见 [另一种判别式估计与临界点复核](agent_geo/Multisection_Review.md)，两种坏纤维计法给同一统一界。未把 Picard–Fuchs 局部稿用作输入。

## 第六轮

[XIII.21 的另一算法](agent_geo/Multisection_Review.md) 和 [XIII.22 的分裂平面复核](agent_geo/Reduction_Review.md)。解析代理按基线方程枚举，几何审查代理重放其完整输出，主代理按有理基点和商空间方向另写 [正向算法](scripts/sections_replay.py)，两程序的四个候选组与端点断言吻合。重写程序开发时曾有共轭点格未全部到达、常数点用 Python 整数处理及模 13 零向量判断错误，修正后完整退出码为零。两位代理分别反查 §6.1 的相交长度，核对了泛平面处的方向、Galois 约束、分裂与非分裂降次及全部重数表。

## 第七轮

[XIII.23 反审](agent_geo/Log_Nonresonance_Review.md) 重做素因子计数、类群 Fourier 一致性和网格并合。[XIII.24 独立核对](HB_Audit.md) 包括 HB 原始短和定理条件、筛法方向与指数余量。XIII.25 主代理重跑 branch_resultant.py，核查相对结果式和二次范数。XIII.26 的 [椭圆对数反审](agent_geo/Branch_Log_Review.md) 指出直接使用 David 原定理时大点高度与系数的约束，已改用 [Ably 定理 2.1](https://archive.numdam.org/item/10.5802/aif.1745.pdf#page=4) 的 CM 版本并逐项复查参数，保留单端对数幂限制。

## C08 之后的更新

[粗因子定理复核](agent_geo/Irving_AP_Review.md) 另查了主理想的根、HB 短和参数与固定目标核。XIII.24 定量非共振补足系数高度约束。[两支近平方反审](agent_geo/Irving_Cubic_Review.md) 指出原 §9 的薄支模数大于 b 时无样本。已核工作稿改为 $M\le X^{\lambda-\epsilon_0}$ 与原上限同时满足，非平方 b 计数另按平方根模数证明。

[双层筛反审](agent_geo/Coupled_Sieve_Review.md) 核实分块权、两次 Fourier 误差及大平方因子的交叉删除，早期漏掉 $p\mid(u,v)$ 的情形由指定 $k>X^{.007}$ 修复。[相位分组反审](agent_geo/Irving_Transfer_Review.md) 和主审均确认初始方案必假，已用无重复素数的混合进制修复。合并双筛后的总误差指数上限 $0.998569+\epsilon$。主审查过 [Linnik 输入](https://www.math.ksu.edu/~cvs/le_spencer-intersective.pdf#page=8)。这里只需要某个绝对幂。

## C09 之后

[高频及特殊盒平方筛](agent_geo/Irving_High_Review.md) 与 [覆盖及过渡区间上界](agent_geo/Transition_Square_Sieve_Review.md) 已分别核对。主审还核对了 [HB 定理 2](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=3) 的四项、[Wang 定理 1.2](https://arxiv.org/pdf/2108.05496#page=3) 的定性结论及全模数推导。早期互反草稿 T 的常数项多了 $2ac$，已复算更正为 $-2b^2$。非整扩集只作正上界，不能用于精确等式。

## C10 以后

- [二维估计与周期权](agent_geo/Cubic_Weyl_Review.md) 及 [三维乘子](agent_geo/Gamma_Three_Review.md) 通过。完整的两次按周期分组的 Cauchy 证明确保任意剩余类权不会在差分中重新出现。
- [全三元组及强化 Weyl 反审](agent_geo/Full_Triple_Review.md)、[另一份局部证明](agent_analytic/Triple_Review.md) 均通过。正文分别写出正负平方的字符和，零差已由 $|v|\gg ud^4 X^{.9}$ 直接排除。重跑 [局部脚本](agent_analytic/verify_triple.py) 的 7 个模数，公共重数依次为 24、57、120、183、600、900、2793。有限重算仅作交叉检查。

## C12 补充反向检查

XIII.36 与 XIII.39 已由另一条辅助线程复算各误差、计数口径和奇素数及 2、3 的提升。去平方参数尚余 .0000035 绝对指数，使用时须把所有可任选的小幂损失合并在此以内。局部平方的存在概率和根数均值不能互代。硬截断以整数点根 $1\le r\le d$ 取代表，端点按闭上界，双计时容斥交集是 $O_\epsilon(X^{.671+\epsilon})$。未审定文献优先权。

主审复核了 XIII.37 的两种尺寸情形。Roth 下界仅用于控制方向窗和尺寸，$k=0$ 明确不计。XIII.38 由 [几何复审](agent_geo/Boundary_Approximation_Review.md) 和 [消元复审](agent_analytic/Moving_Review.md) 检查。主文补明交叉型签名的几何来源，不依赖外部文档的 OCR。尖点初型不能沿用相同辅助截面，见几何复审 §10。

[三篇推论的独立记录](agent_geo/Triple_Corollaries_Review.md) 已归档。主审另逐项验过 [移动中心消元](agent_analytic/Moving_Review.md) 式 (D) 至 (I)。缩放后 $R=r^{-12}$，每层升次不超过 $3h$，给末项例外列保留 $3D_i-1$ 次系数。逐层已解行到下一步的列号相同，所以转移高度在链上可加抵消。最后的 $i>N$ 行亦计入。认可 XIII.38 的更强余量。

## C13 反审

[XIII.40 反向审查](agent_geo/Tangent_Determinant_Review.md) 逐项核对六次模型、特殊种子、低次曲线、四变量行列式和误差优化。原试算把 $y^0,y^1$ 两层只算一次，导致覆盖指数过大，已订正为普通情况下 $\theta^2=\alpha(4-\alpha)(6-2\alpha)/24$。$a=2$ 与 $a=0$ 均不使用 $1/\lambda$。$U=V$ 时 $C=0$ 分支为可分二次。更细的迹限制未用于此版。

90 盒增量在同一已审内核上完成，原 80 的全部 294 个不限 y 轨道保留。独立汇总按集合检查边界、零值、两个 z 和逐整数 T 的结果。未声称两套独立搜索。

## C14 反审

XIII.41 的迹及四变量中间步骤见 [复核 §7](agent_geo/Tangent_Determinant_Review.md)。独立辅助线程又逐项核算了六变量图在 $t=0$ 的最高部分维数、固定单项式集分格、$C=0$ 退化、特殊种子的 k 投影及全部端点。两条新坐标取首尾的组合，若再简单插入一个中间坐标，最高部分会有额外三维分量，不能照搬正则列乘积。长段 .997 留有吸收任意小幂及对数的余地。

## C15 反审

XIII.42 已完成 [§§7–13](agent_geo/Tangent_Determinant_Review.md) 的反审。尤其是最高系数满射用了每个 M 的上界与维数下界同时取等。函数在固定坏素数也必须有统一分母。覆盖中只用独立的单项式，不用声称它们张成全部函数。固定 M 后才允许令 T 趋于无穷。投影有三坐标自然上界，只用横坐标界的版本没有签核。

XIII.43 主审交叉核对了 X.89 末段 48×51 满秩、X.116 §1 的稠密开集与切丛次数。注意种子参数为 $t=1$，导数共同消失处是 $t=0$。固定仿射点的传递族若存在零度商，则其总评价秩至多一，和固定首项参数化只剩平移矛盾。未把这些几何性质升级为有理点。
XIII.44 主审核了四次式符号、三种插值的分母、模 13 剩余类、两种范数一单位的 3 进首项和固定非零参数的除数表，并从 agent_analytic 目录重跑 verify_auxiliary.py（最后为 cross 196560 8 0）。数据中使用同一 90 盒搜索所得 160 见证子集。没有声称穷尽 160 盒。

## C16 反审

[满秩及奇点](agent_geo/Rank3_Contact_Review.md) 的反审发现初稿中混淆 $N(ab)$ 和 $N(a/b)$。H 的零点条件是 $D=-1/N(ab)$，迹条件却要用 $a/b$。现已更正并重新通过。非比例结点在外时不允许默认三次平方根有理，在内时交数应对两支求和。主审反向核过有理短模型和六次式系数，重跑 rank3_resultants.py 0 -1 与 0 2，结果式次数及所有公因子相符。移动种子检验由常数项、两个非恒分量和代回 E 的断言辅助，有限窗属数值记录。

[四次式](agent_geo/Quartic_Auxiliary_Review.md) 的后续审查独立核到 §7。对交换对应，主审核对了辅助矩阵恢复公式、三次幂类乘法和反演。特别地，当 $v_2(n)<0$ 时 $v_2(2u)\equiv1\bmod3$，这一步用于排除立方根在有理域；5 处约化和实二次域的立方根唯一性也均核过。重跑 verify_exchange.py，末步分母 16938 比特，$v_2(n)=-12$。

## C17 反审

XIII.49 的 [几何终审](agent_geo/Ramified_Seed_Review.md) 复核了锥顶、降阶、临界点有理性、对任意负赋值的界及所有因子。[第二条独立计算](agent_analytic/Ramified_Verification.md) 以三次范数梯度生成了五个多项式，和主稿迹计算交叉验证。两个实现均用 FLINT。$T_0$ 须在原配方恢复二次判别式，不能只靠结果式。两线程都重算此退化消元。$T_3,T_4$ 各有额外独立排除。$T_2$ 的完整二进证书由几何线程再查。

XIII.50 主审核算次数 4 与 3、临界值消耗及三重根对应的比值 −1/8。XIII.51 主审检查 2 进群指数、低次数坐标无二倍、四次式预解的三循环与无穷远好约化，并复跑 verify_variable.py。对固定有限族取有限并，不对全部切点作统一断言。

100 盒重跑 [只读核验](scripts/verify.py)，复核 1252 个半开区间、每块粗筛数量、版本指纹、359 条轨道的整数平方、两个 z 根，逐个整数 T 的集合重计。共用底层搜索核，未从头独立重扫。

## 比例接触与补充复算

XIII.52 的 [反审](agent_geo/Proportional_Contact_Review.md) 独立核算两种平方条件、二同源下降、两个临界点的有理性和恢复方程，重算八次式可分及二次项无消失。§2 用到的平方是两个临界点合计得到的有理平方，未假设临界点各自有理。

[独立抽查](scripts/census_check.py) 不调用 search.dll。共 7859 个 x，包含所有 358 个命中横坐标、1252 块各自的首尾和每块四个由端点哈希选择的位置。用 FLINT 分解 $x^3-2$，逐个验证素性、乘积，再枚举 506210 个带符号约数 z 并直接对 $(2-x^3)/z-z$ 作整数平方判断。不用原模筛。与原输出 [逐项一致](checks/census_check.expected.txt)，没有声称独立重扫所有 x。

## 比例接触的补充复核

内部审查代理对 [XIII.53](Residual_Parameter_Check.md) §§1–3 反算三项系数、模 8 和模 3 推导、全部结果式、剩余等式与素因子同余类，未见反例。§4 由主稿编写两套枚举方法独立重算，素因子生成、模除法与整数回代不同。共享相同的数学必要条件与模数。这一数值范围没有外部独立重扫。

对 [XIII.54](Pell_Inverse.md) 的反向公式，内部审查代理核对了共临界处的局部同构、D 可能有三重根、换元符号、恒定首系数分母界及单位轨道有限判定。特别保留了奇异像无有理提升的例外。两次反馈均为项目内部中的数学复核。

## XIII.55 的双重反向审查

两个内部 AI 审查代理分别核对 [3 进障碍](Proportional_Obstruction.md)。第一份复核核实换向后 c 的归一化、Newton 斜率、t 和 q 的首项、恢复系数、配方符号、$y=0$ 时曲线局部阶与 3 进赋值的区别以及模 27 矛盾。第二份复核另给出 $z\equiv1\bmod3$ 时三行系数直接检验，独立核实余下推导。主稿重算了该展开并将其加入定稿。原先经 XIII.53 §2 的长证也保留。两份反馈均为同一项目内的独立推导，未修改稿件。$y\ne0$ 的直接像点推论由 (1) 在该点直接相除得到，不能对未提升的 $y=0$ 点如此相除。

内部审查代理对 [XIII.56](Remaining_Contact.md) 再核 X.34 配方坐标、X.35 的系数恢复、$r=r_0/t$ 吸收、首尾及八次分母界、整数环到格的因子二、单位幂和一般 3 进系数条件。未发现符号或整性遗漏。未据此断言有未验证的候选或正下界。

[正向证书工具](scripts/verify_laurent_seed.py) 的 13 次取值依据为偶 Laurent 式的次数界。主稿运行六个负测试，其中一个错误公式通过种子检验后被恒等式检验拒绝。未据此认定存在正例。

对同一工具的 --solve 扩展，内部审查代理复核了 13 点检验、连分数、符号约化、分母与模数、周期回到起点和实际参数恢复，并只读运行自测。主稿另以 [小范数逐点对照](scripts/verify_small_orbits.py) 检查 648 组 (m,N,E) 和 3192 次逐点同余包含。该对照只对 $|J|\le100$ 范围作直接比较，完整性仍依赖 [证明](Remaining_Contact.md)。

[XIII.57](Trace_Mod9.md) 的二阶环保留非约化的剩余代数。内部审查代理只读重放了全系数枚举，核查分裂情形不能仅选一个嵌入，并在定稿后再次核实由八、六、四次项依次得到 $3F,D,F$ 整，及 §3 真实参数的平方类条件。未发现清分母漏洞。

§4 的分母界另经独立审查。关键是 $S^2=M\bar r/r$ 落在局部次数至多二的域中，不要求 S 自身如此。由此能把正赋值提高到至少 $1/2$，而 D 有理使其赋值从至少 $5/2$ 提至至少 3。

[XIII.58](Moving_Moduli_Seed.md) 已经独立反审。复核了 r 的范数、平方根选择、在二阶环内保留 A、交换 S 与 M/S 后的残差差和输入随精度改变的量词。[测试](scripts/check_moving_moduli.py) 另对 h 取 1、5、25，全部通过整点回代后被恒等式检查正确拒绝。

[XIII.59](Trace_Zero.md) 主程序从 C10 的双变量结果式系数按 X.35 的公式直接特化，内部审查代理从已保存的一般 P、L 出发后特化。两者一致得到 B 次数 2、4 的多项式及允许消去的全部因子，结果式的平方因子平移后最低总次数六，七个系数一致，四个射影点取值均为 2。共享 X.35 的原始代数输入与 FLINT 后端，未宣称完全独立的计算机证明。

[XIII.60](Normal_Cone.md) 内部审查代理核对了历史输入的哈希、两个清分母式、允许剥离的非零因子、对称化递推、变量重用和三个横向变量的联合次数，并运行程序核实两个最低次项。模 3 无公共射影点另由手算确认。主稿清理未使用的调试函数后再次复算。
