# 验收与不确定性

## 动力学

[Sol 初审](certificates/review/Initial_Audit.md) 独立核过 VI.10–12、VI.16，提出 2、5 的反例。VII.1 对 2、3 只需 $H>1$，不能把 5 处的回整或形式群等距性无条件移植。5 处由另一代理用弦切坐标复算，见原始序列〔原档〕。

* [有限生成集证明审稿](certificates/review/Universal_Audit.md) 核查最大值只按每个素数取一次，及固定小倍数清分母后的估计。分子估计中 $D$ 的正赋值以 $\log^-|D|_p$ 进入上界，已按此修正。
* [复乘估计](certificates/review/CM_Audit.md) 与 [任意倍数审稿](certificates/review/Unlimited_Audit.md) 分别核对次数、周期、常数与先后量词。非扭点末步必须使用规范高度的正下界，不能除以可能为零的 $\mathrm h(s)$。当 $x=0$ 时不把乘 $p\ge5$ 计入 $B_p$，因为点为三扭。只有分母界已固定后才对 $xy=0$ 援引固定有限处的 Siegel 结论。
* 有效性仍有限制。子空间定理的有限例外没有变成可执行的全局高度上界。没有列出全部可返回点或最短全局回整词。

## 十二次

1. [变号商审稿](certificates/review/Sign_Audit.md) 核查换元、最外根和奇根数。[三阶作用的审稿](certificates/review/Split_Tangent.md) 处理早于二阶的源平移。旧的[根盘草案](certificates/review/Split_Audit.md)仅供查看失败原因。没有用等模即无重根的错误推论。
2. [约化分类](certificates/review/Reduction_Audit.md) 发现只检查素域三图会漏掉不分裂子盘，补入二次扩域和回指原种子的条件。该审稿的低阶中间列表由 VII.15 进一步收紧。[低次补审](certificates/review/Reduction_Low_Degree_Audit.md) 仅针对 13，不将 $-8$ 非平方移到 19。
3. [合并圆](certificates/review/Merge_Audit.md) 与[最后两盘](certificates/review/Small_Bridge_Audit.md) 核过收敛边界、尺度、三根的 Galois 轨道和分歧。VII.20 直接在严格外环使用最大根证明，避免在另一极点所在单位圆上错误展开。
4. [枚举实现审稿](certificates/review/Screen_Audit.md) 核过范数行、三种换参群、位筛、精确平方、子盘及命中日志。另一实现的核验〔原档〕 逐行重验余式、逐条重构平方、检查二次域种子。split30 的 $T=0$ 端允许极点，不能要求两个分子均被分母整除。只需无穷端 $z$ 满三阶而横坐标未满。主代理的 replay.py 单独在素域验证平方常数，避免只在二次域验证而漏掉素域的非平方单位。
5. [零迹、单端和全局推论](certificates/review/Global_Audit.md) 核查了 VII.22–24。VII.23 的 13 进次数箱由非立方、非平方与两张多项式空表直接得出。

## 独立性的边界

模型、计算软件和文件路径见。不同代理阅读了必要的原证明或公式，属于独立重推与反例审查。模 19 大表只进行了一个完整生成和位筛流程。审稿者未另写一套完全独立的大表穷举，故表的无漏项性仍依赖公开的轨道论证、生成程序和位筛代码。快速核验能检查每条规范余式和命中是否正确，不能代替穷举。模 13 的全表还用临时目录重建。没有新增 Lean 验证或外部同行评审。
