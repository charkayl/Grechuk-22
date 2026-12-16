# 独立审计与证明边界

恢复后的更新见本页后段。

## 16:38 旧快照 · 独立审计暂停索引

最近通过原范围审查的记录如下。保留各项依赖、抽查与未重验范围，不将审稿当作形式化。

| 证明链 | 常规审查 | 关键复审 |
|---|---|---|
| X.93–95 | [R66](certificates/review/Six_Term_Audit.md) 和 [R67](certificates/review/Iterated_Audit.md) | [B35r](certificates/recheck/Six_Term_Recheck.md) |
| X.96–97 | [R68](certificates/review/Jet_Descent_Audit.md) | [B36](certificates/recheck/Jet_Descent_Recheck.md) |
| X.98–99 | [R69–70](certificates/review/Local_Growth_Audit.md) | [B37blind](certificates/recheck/Local_Growth_Recheck.md) |
| X.100–103 | [R71–73](certificates/review/Gluing_Audit.md) 和 [标准库复算](certificates/review/real12_fraction.txt) | [B38](certificates/recheck/Gluing_Recheck.md) |

C38 只收到计算代理报告，未签署。见 暂停未完成项〔原档〕。早期复审保留在 certificates/review 和 certificates/recheck。

## X.104–139

- X.104–105 依赖 X.100 的精确盒与 C38 的指定线。C39 及主端另算同一子式，见 [R74](certificates/review/R74.md)、[R75](certificates/review/R75.md)、[B39](certificates/recheck/B39.md)。
- X.106–110 分别核过范数分解、局部秩、有限域表、二进与三进接口。见 [R76](certificates/review/R76.md)、[R77](certificates/review/R77.md)、[R78](certificates/review/R78.md)、[R79](certificates/review/R79.md)、[B40](certificates/recheck/B40.md)。
- X.111–112 见 [R80](certificates/review/R80.md)、[R81](certificates/review/R81.md)、[B41](certificates/recheck/B41.md)。B41 提到可强制最小系数域非平凡，那是独立加强建议，正文未使用。
- X.113 局部部分定理见 [R82](certificates/review/R82.md)。Sol 另已核五次外的次数类与几何推广，奇异点保留。主端接受。二次非分歧扩域中有反例，不能推广到全部三进局部扩域。

以上无新增 Lean 验证。

X.114–115 见 [R83](certificates/review/R83.md)、[R84](certificates/review/R84.md)、[B42](certificates/recheck/B42.md)。主端验收并在 X.115 的原证明中补明扣除除子时的边界值、有限域扭转的坐标下降。所用 Lang–Weil 族的次数先固定，不能在同一个阈值中任意改变。

X.116 已通过 [R85](certificates/review/R85.md)。初步推导若在所有满秩点使用叉积满射，会遗漏公共导数因子次数为 2M−1 的情况。正文已用 y 最高系数的非常数性缩小开集，且三张像的公共点问题只对仿射部分讨论。

[B43](certificates/recheck/B43.md) 已完成独立复审。X.116 通过。X.117 使用 [R86](certificates/review/R86.md) 及第二阶段的有理点群约化，Q 明确取三坐标 13 进整的原曲面点。若给 Q 另行扩域，正文要求其剩余次数亦不被 3 整除，B43 列出不加这一条时的反例。X.118 见 [R87](certificates/review/R87.md)，分母压缩与弦公式无条件，有限性使用 [X.79](proofs/Radical_Transfer.md) 所列外部三项 abc。未进行新的 Lean 重放。主端已核对全部适用边界。

[X.119–120](proofs/Moving_Chords.md) 已由 [R88](certificates/review/R88.md)、[R89](certificates/review/R89.md)、[B44](certificates/recheck/B44.md) 核查。高次 s 仅覆盖指定 B 及约化条件。线性方向推论依赖 VI.7 的 7 进、13 进种子假设，两个端点均须有相应种子。主端补明了两处量词并采用 B44 模 5 旁证，没有重做 VI.7。

X.121 的判别式、符号、X.31 正负号均经 [R90](certificates/review/R90.md) 核查，主端接受。X.122–124 由 R90 及 [R91](certificates/review/R91.md) 常规核查，保留外部输入，另作独立复审。

X.122–124 的 [独立复审 B45](certificates/recheck/B45.md) 已通过，主端接受。正文注明普通交叉仅含两支，补入了 HA₄ 齐次例外式的限制及大底数假设。此审核接受 VQ、HA₄ 作为明确前提，未重放其 Lean 工程。

X.125–126 的常规审核见 [R92](certificates/review/R92.md)、[R93](certificates/review/R93.md)，数值分式见 [C54](certificates/compute/C54/README.md)。B46 在独立复核。

[B46](certificates/recheck/B46.md)、[R94](certificates/review/R94.md) 和 [C55](certificates/compute/C55/README.md) 已归档。主端接受 X.125–126，并采纳两份审查都核对的五倍平方恒等式，从新版中移去 Roth。有效性的前提是 X.79 列出的有效整数 abc。本机没有重放外部解答。

X.127–129 由 [Sol R95](certificates/review/R95.md)、[R96](certificates/review/R96.md) 及 [Astra B47](certificates/recheck/B47.md) 分别复核。主端核对了 (128a) 的公因子方向、末步整纵坐标强制的单位条件、第一步非整纤维、固定门槛下的高度损失和扭点。采纳外部整数 abc 时签署上述有限性。对指定种子只声称有效上集，未决定任意长度可达性。当时 X.130–131 尚未签署，后续复审见下文。

X.130–131 由 [R97](certificates/review/R97.md) 及 [B48](certificates/recheck/B48.md) 复审。两份独立推导均核对微分截断和二阶系数。主端确认只对固定例外集合计数，没有统一枚举例外曲线。未核验所引外部大定理的本机 Lean 解答。

X.132 由 [R98](certificates/review/R98.md) 和 [B49](certificates/recheck/B49.md) 分别核对。X.133 由 [R99](certificates/review/R99.md) 和 [B50](certificates/recheck/B50.md) 审查。主端补上所有非主余类消失的支撑比较，已接受两个限定结论。早期 3 进草稿〔原档〕 保留，最终论证以 X.132–133 为准。

X.134–135 已经 [R100](certificates/review/R100.md)、[R101](certificates/review/R101.md) 和 [B51](certificates/recheck/B51.md) 审查。主端核对了正负二倍的纵坐标恒等式、3 进临界壳、Laurent 两端同半径的退化、IX.1 的原始性口径与计数。采用其明确前提，签署两个限定结果。

[R102](certificates/review/R102.md) 核对了 X.136。[R103](certificates/review/R103.md) 与 [B52](certificates/recheck/B52.md) 分别核对 X.137。主端接受，明确小范数支采用 X.133，有限系数归一化不要求离散值群。[R104](certificates/review/R104.md) 审 X.138，已补正 s=0 的权重边界和末节适用条件。

[R104](certificates/review/R104.md)、[R105](certificates/review/R105.md) 与 [B53](certificates/recheck/B53.md) 已归档。主端确认修订后的 X.138–139 在所列条件下成立。根合并时比较的是最简分母的极点数。X.139 的常数 8 依赖单端的两个普通导数，双端没有这个严格差额。
