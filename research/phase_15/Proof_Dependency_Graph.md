# 证明依赖图

箭头含义为右边调用左边。每个名称对应本目录同名 md。各稿内部记号局部有效，尤其不能将因子盒的 $Y$ 与原 z 格的 $Y$ 等同。

## A 与 C

|输入|推出|用途和边界|
|---|---|---|
|原式与 $uv=n^3+2$|Genuine_Divisor_Hits → False_Tubes、Tubes_Audit、Sharp_Near_Squares → Sharp_Audit|有理系数空区、伪样本及达到序列。结论只在指定管内|
|投影 $(n,u)$ 的开集逆映射及单项式比较|Irrational_Slope|已知合格真点序列后才可推稠密|
|XIII 全三元分布及 XIV Divisor_Square_Arcs (5)|Prime_Root_Balance → Prime_Audit → Analytic_Review §2|预筛、根位置的负项与素幂预算。缺中心下界|
|精确乘积整除|Deletion_Resistance → New_Statistics|大模数单点隔离和距离检验|
|平方筛、有限 Fourier 矩阵|Row_Column_Deletion → Scalar_Resolution|原候选盒及全标量区间的实权反例|
|粗数正交、整数 CRT 及多二次域范数|Resolution_Audit §§2–5|正整数重数与标记内恢复，不允许任意外删后只用分开直方图|
|逐行列的稀疏性、子集和与局部引理|Integer_Trades|原盒附带删点的整数反例。真实因子只得带例外集版本|
|XIV Resonance 和有理展开|Homogeneous_Gaps → Homogeneous_Audit|齐次矩形空区，退化方向分类与常数核验|
|解析核 §3、XIV Divisor_Square_Arcs (5)、(8)|Prime_Dilation|保留真实乘积的素平方缩放及放大权，缺高端非对角相关|

## B

- 原 z 格分子合并及二维 Poisson → Cross_Modulus_Cancellation §1。§§2–3 的 Fourier 层和几何互异性用于 §§4–5 的部分合分母估计。§6 乘法特征恒等式可独立核验。§7 径向单值群、素幂与乘性均值用于全分母绝对一矩节省。§8 另加相应两曲线族 GRH。§9 更换半宽，不用 GRH。
- z 方向 Poisson 和 Parseval → Positive_Mass_Arcs → Analytic_Review §§1、4。该处前一个构造抵消整个中心，后一个构造另保留零频。
- 基本判别式的二次 Gauss 和及普通 Poisson → Analytic_Review §3 的自对偶、精确核。正性仅另需有限证书。合并 §4、[X.65](../phase_10_continuation/proofs/Singular_Series.md) 和 [XIII H1](../phase_13/agent_analytic/HardTail.md) → §5。
- §5 的 $K_q$ 分解及椭圆曲线局部计数 → Axis_Cancellation。各轴 GRH 给任意小幂损失。另用各自 R、R'，第一轴完整幂次节省还用 P。Axis_Tail 以对数节省替换该幂次，省去 P。
- 仅精确自对偶、二维 Poisson、XIII H1 → Mixed_Only 及 Long_Bands。**不依赖**轴估计、单值群、GRH、R、R' 或 P。换权后只留下双非零频，所需分母更长。零均值抵消对所有未知真点数量都成立。

- Analytic_Review §3 → Prime_Phases → Prime_Square_Phases §§2–3 → Integer_Phase_Test。最后一步同时用 XIV Divisor_Square_Arcs (5)。Prime_Square_Phases 的 §§4–5 是另一应用，使用 Long_Bands 及 XIII 的 Hecke 局部和增长估计，固定 p 的 (11) 不用于真实乘积。

## D

- X.9、X.50 用于比较既有结论。Integral_Secant_Graph 的搜索上界和三点复核独立按整数展开，图的枚举调用固定 SHA256 的 [见证表](checks/witnesses.csv)。生成和审查程序见 [复算说明](Reproduction.md)。
- $uv=n^3+2$ 与短格向量 → Moving_Number_Field → Moving_Audit。范数解释可调用 XIV Blind_Fibers 的纯三次域类数一，初等变换本身不需要类数定理。短表示界使用 Roth，无有效阈值。

## 最后一次合并

- Prime_Square_Phases §§2–4 的完全平均、Analytic_Review 的自对偶和独立的 Near_Cusp 五列估计 → Hard_Box_Phases (2) → 加入超过周期的小段 → (5)。§4 的 abc 假设只用于消灭余区，(5) 不需要该假设。无向 Prime_Dilation 高端估计的反推。
- XIV Blind_Fibers、所引 $Y^2=X^3+1$ 有理点分类及文内辅助曲线论证 → Beyond_Secants。该路线和割线图没有相互证明。
- 单独从原式用三次判别式、Siegel、数域类群与单位定理、圆锥参数化及 Roth → Cubic_Field_Gap §§1–4。仅沿用硬壳记号，无解析命题输入。Alternative_Approaches 的切向式另由展开和 Siegel 得到。
- 所有计算与证明的依赖以各稿正文为准。final_crosscheck 只核对有限个参数，不是任何无界结论的依据。
