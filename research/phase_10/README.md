> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Grechuk 22 · 第十阶段
## The Arithmetic of Existence

**截至 2026 年 12 月 14 日，未判定整数解有限或无限。** 本轮最高为项目内 B 级部分成果。没有从计算实验推断无穷性。公开资料核查见[文献](Literature.md)。

对 $z^2+y^2z+x^3-2=0$，令 $u=-z,\ v=z+y^2$，则 $uv=x^3-2$。问题是同一整数分配的 $w=u+v$ 何时恰为非负平方。

### 最值得接续的三个结果

1. [X.17–18](Short_Frequencies.md) 对正整数 $w$ 用长度随 $\sqrt w$ 变化的三角权检测平方。在 $x=-n$ 的指定因子区间，候选底数有线性下界，频率和的**零频项**至少按 $N^{1/642}$ 增长，所有非平方对完整核的贡献合计趋零。其余频率的负向贡献尚未控制。
2. [X.19](Full_Spectrum.md) 将核平方后，全部有符号分配在所有高度上的非平方贡献总和有限。由此得到一个与原题无穷性等价的非负级数。**没有证明它发散**。这是本轮最接近全局存在性的结果。
3. [X.1–2](Square_Value_Distribution.md) 对较小因子不超过 $N$ 的全体整点，得到 $O_\epsilon(N/(\log N)^{(3-\sqrt3)/18-\epsilon})$。还可把因子阈值提高一个小的对数幂。两因子都大时没有这个无条件结论。

[精确计数](Existence_Strategies.md) · [增长同余块](Integral_Point_Lower_Bounds.md) · [高阶矩与条件均值](Higher_Moment_Refinement.md) · [局部反例](Independent_Arithmetic_Approaches.md) · [平方间距](Square_Gap.md)

[分块返回](Block_Return_Dynamics.md) · [非周期试验](Nonperiodic_Constructions.md) · [奇倍数](Unbounded_Odd_Multiplication.md) · [三次数域](Cubic_Field_Descent.md) · [十二次延续](Degree12_Continuation.md) · [本原投影](Quartic_Monodromy.md)

### 审计和交接

- 与下一阶段〔原档〕给出原档位置、依赖及未完成的不等式。
- [定理登记 X.1–19](Proven_Lemmas.md)、[审稿及修正](Independent_Audit.md)、[失败路线](Failed_Approaches.md)分别记录证明、反例和适用边界。

本目录是独立归档。旧阶段只读。正式稿以本目录根部的文件为准。certificates 下的实验输入、送审快照和审稿反映当时版本，保留原有文件名和已订正的历史文字是为了比对。没有生成 FINAL_PROOF.md。
