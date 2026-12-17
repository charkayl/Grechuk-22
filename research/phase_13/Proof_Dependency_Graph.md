# 证明依赖

- 历史恢复按 [XI 索引](../phase_11/Historical_Results.md)、[XII 签核](../phase_12/Mathematical_Signoff.md) 追溯。VI.7 的有限域证书经过隔离重放。
- VI.7 + Siegel + 单位定理 → XII.5。此链给出超过平方根的稠密判据。VI.7 + X.85 + VQ → XII.3 固定族引理，后者只供移动种子使用。
- XII.4 坐标 → XIII.1 六次关联 → XIII.2 局部与计数。XII.4 无穷三次式 + 新模 13 证书 + 极小椭圆曲面公式 → XIII.3。XIII.1、3 + VQ + 曲线计数 → XIII.4。固定有理规则的高低次数界未作为独立参数定理的输入。
- X.64 + X.65 → 有序正奇异级数。局部导子、Hecke 函数方程、Arb 及有理实积分另给 XIII.7 的无穷乘积区间。截断值不替代无穷常数。
- X.66–68 + Fourier–Deligne、Deligne 权界、分解理论、Shiu → XIII.5。幺正群极限另用显式行列式与 Eisenstein 整数。平移独立 + 差分 + 固定模素数定理 + XIII.5 → XIII.6。
- X.65、67、69 + 互素扭转消去 + Hecke 均方 → XIII.8 有符号上界。XIII.6 → 同一部分的绝对下界。
- X.66–68 + 三四次和、Gram 正交投影 → XIII.9。实权版本需 Airy 层，单频复权版本不需该项。XIII.10 可用初等 Fejér、固定域 Chebotarev 或逐 x 除数法。双频 Airy + 高素幂引理 + Gram 装配 → XIII.11。
- 真实有限下界只需 [轨道见证](checks/T80/orbits.csv) 逐行回代。精确闭盒另依赖区块全覆盖、确定性素性范围与程序。所有箭头均未指向真实无穷性或有限性。

- [XIII.11 的第二次审查](agent_geo/Dual_Arcs_Review.md) 和 [素幂](agent_geo/DualPrime.md) 同时检查了两单位退化列。XIII.11 的主陈述只取 $\delta<2/73$，不需额外的局部优化。
- [非零 y 局部界](agent_analytic/FullLocal.md) + 低分母矩阵的嵌套逆 + 高频率挖零 + Poisson → [XIII.12](Full_Frequency_Test.md)。该路线从 [Walsh](agent_analytic/Walsh.md) 的正插值问题发展而来，全频证明不要求先证明 Walsh 多项式的可逆性。

- X.9、X.50、Roth、有限秩群单位方程 + 三次分歧与解析行列式 → [XIII.13](Free_Chords.md)。复核真端点表无路径独立于上界。
- XIII.5–6 的几何单值群 + 同平移不同缩放 + 短区间差分、Cauchy → [XIII.14](agent_analytic/Coprime.md)。仅在已选分母上达到所需误差。

- Poisson + Hasse + 平移自交的局部重数 + 不同素数比值间距 → [XIII.15](Quartic_Target.md)。
- 低方向中，数域短向量、近似行列式、Minkowski、结式、素数幂稳相、[退化轴](agent_analytic/QuarticDegenerate.md) → [XIII.16](agent_analytic/QuarticTangents.md)。只在列出全部有理整数截距时用 $Y^2=X^3+2$ 整点分类。
- 固定中心的二次式 + T5、T6 的局部限制 → [XIII.17](Centre_Packets.md)。其负主项不依赖整个四次式行列式估计。

## 边界与次数

27 线与算术 Picard、Siegel、X.50 → XIII.18 的公用部分。无穷平面内另用线性笔，光滑方向用 Geiser，尖点方向用垂直笔。复有理椭圆面、实 Betti 指标公式 → XIII.19 和 XIII.20。XIII.20 的几何式独立于 XIII.18 的算术排除，另用纤维积归一化、局部吹起和判别式次数。

XIII.20 的局部交数与边界簇 → XIII.21。XIII.18、XIII.19、13 进 Laurent 约化、[有理截面枚举](agent_analytic/Pencil_F13.py)、[另写重放](scripts/sections_replay.py)、极阶保持及泛平面特化 → XIII.22。不依赖 VI.7、第三阶段的六次定理或 VQ。

Siegel–Walfisz、CRT、有限群 Fourier → XIII.23。HB 定理 2、一维线性下界筛、素理想定理、Hasse 界 → XIII.24。两者各自有无界真命中推出稠密的独立判据。第三交点、27 线及结果式 → XIII.25。XIII.25、固定 CM 曲线的秩与 Ably 定理 2.1 → XIII.26。不使用 Vojta 猜想。

- XIII.24 同余版 §5 → XIII.27 三次族的比较背景，XIII.27 本身直接使用一维筛与 Weyl。XIII.24 同余版 §§2–5 → XIII.28 双层筛，未假定一般三次值平方自由的筛后渐近。
- XIII.28 + [试验组 §§2–5](agent_analytic/Irving_Transfer.md) 的实相位、数字计数及变权 Poisson + Linnik → XIII.29。初版 (5) 的错误构造意图不作正面证据。

- XIII.29 + 实相位间距 → XIII.30。特殊盒上界另用 HB 和平方筛，未使用间距。
- 小乘子坐标变换、短弧计数、二阶矩 → XIII.31。XIII.31 + 循环理想 + 初等平方筛 + HB → XIII.32。
- XIII.31 + 精确保留小模相位 + 本原性截断 + HB → XIII.33。取上界时放开的小模变量在这里必须恢复。

- 三维覆盖 + 周期权 + XIII.33 的二维互反 → XIII.34。方差先保留未知支集计数再解不等式。
- 三维覆盖 + 周期权 + XIII.33 §§2,5,10 + 精确 m 个提升类 + 局部范数纤维计数 → XIII.35。独立于旧的一维 Rosser 权。仅在最终合并小因子段时用 XIII.32。

- XIII.35 + 三维乘子重新选参 + 特征二阶矩 → XIII.36。坏素数单位范数与局部参数 → 加入任意模数上的光滑约束。
- X.62 的矩阵结构 + Roth + 方向间距 → XIII.37。无需 XIII.35。
- XIII.18 的几何 Picard 群计算及有理不变部分 + 三次吹起 + Kodaira + 整系数线性系 → XIII.38。
- XIII.34 短矩形 + XIII.33 根数主项 → XIII.39。不能推出中间段首项或真平方。

- XIII.1–3 + VI.7 + 平面不等长盒行列式 + 四变量曲面逐层辅助方程 → XIII.40。无 VQ 输入。
- 搜索核与分块验算 → 90 盒完整计数。更大盒的下界只依赖给出的整数见证。

- XIII.40 + 三次点处的主部、迹恒等式及六变量图的完全交过滤 → XIII.41。另有只用一次迹的加强正核实。

- XIII.40 的行列式引理 + XIII.41 的迹及低次曲线 + 有限处局部线性条件维数、极点检测和新坐标图 → XIII.42。投影次幂结论不需加平方根变量。
- X.89 + X.111 + X.116 + SNC 边界计算 → XIII.43。
- 三次范数恒等式、插值、整除、单位群 3 进首项 → XIII.44。

- X.25 正向构造 + 满秩线性代数 + Galois 匹配 → XIII.45。证明几何不可约只在该模型内。
- XIII.45 + 迹配对 + 费马三次定理 + 三次曲线正规化 → XIII.46。
- XIII.45 的规范式 + 平面二次曲线参数化 + 两次整系数结果式 → XIII.47。有限盒筛选独立于符号消元。
- 辅助行列式恒等式 + 弦切律 + 5 处好约化 + 局部紧性 → XIII.48。只得到有理交换轨道。

- X.34 + 公共临界点的三次范数 + 通用结果式 + $T_0$ 恢复配方 + 二进赋值 → XIII.49。Hensel 与 Faltings 的中间证明不必使用。
- X.25 的几何设置 + 四次范数 + Riemann–Hurwitz → XIII.50。
- XIII.48 + 切线参数化 + 二进群与除二曲线 + Faltings、Siegel → XIII.51 的限制。Iwaniec 只用于可选择殆素数分母的陈述。
- T=90 的 824 块 + 428 块 + 正 x 裁剪 → T=100 确数。更大盒只需见证表自身。

- XIII.50 的投影及接触正规式 + 纤维积分歧表 + 二同源下降 + 判别式 + Faltings → XIII.52。与 XIII.49 的锥顶消元独立。

- XIII.52 §3 + a 的平方类 + 2、3 处及结果式 → XIII.53 §§1–3。另加两套有限枚举 → XIII.53 §4。
- XIII.52 (1) 及指定的两处分歧 + 显式正规化 + Pell 定理 → XIII.54。对给定输入不依赖 Faltings 或任何搜索界。

- XIII.50 的四次范数接触式 → XIII.52 §§1–2 分歧和全偶排除、§3 的 t、q、a 公式 → XIII.53 §1 的三系数展开 → 直接 3 进选向 + 奇赋值平方类障碍 → **XIII.55**。不使用亏格三有理点有限性、参数枚举、XIII.54 或 XIII.49。若要控制未提升的零 y 像点总数，额外用固定椭圆曲线的 Siegel 定理。

- X.34 配方 + X.35–X.37 + XIII.49、55 → XIII.56 §1。X.35 恒等式 + 代数整数首项界 + Pell 定理 → §2。XIII.50 配方 + XIII.55 §2 同样的论证 → §3。

- X.35 (38)–(39) + 秩二自由环 + 模 3、9 的全系数枚举 → XIII.57 §§1–2。再加 XIII.56 的实际范数参数和 Hensel 引理 → XIII.57 §3。

- XIII.57 §3 + 二次局部域赋值群 + 实际种子回代 → §4 的 $9\mid F,\ 27\mid D$。

- X.35 的变量定义 + 显式参数和交换对合 → XIII.58。XIII.57 的约束用于说明反例通过哪些测试。非恒等性本身由交换直接证明。

- X.35 (39)–(40) + XIII.57 模 3 必要条件 + 迹零特化 + 结果式与模 3 齐次检验 → XIII.59。无需 XIII.58 或带种子条件。

- X.35 (39)–(40) + XIII.57 的模 3 部分 + 对称化和移动中心平移 + 二阶环导出的两个必要式 → XIII.60。该证明无需 XIII.59 的结果式、种子条件或对 e 的任何上界。
