# 来源与适用性

2026-12-16 上海时间核对 [OpenAI/math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676)，启动与 15:50 复查的 main 同为 **d8a83e95f2784780115951f4e26343f0de305676**。本期未运行外部证明代码。版本及文件散列见[稿源清单](checks/source_manifest.json)。本版只链接外部稿源。

- [详细审计](agent_lit/audit.md) 逐项列出更新、相关撤稿、勘误、声明与形式化差别，以及 [18 项比对](agent_lit/mit_hash_check.csv)。12 月 12 日合并 0a7d702 的部分 Comparator 题面与解答出现辅助项比较问题，14 日更新后，MIT 发布了新版复核。查阅的 [仓库说明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md) 提醒不同稿件处于不同验证阶段。[历史](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md) 中已见的十月撤稿不涉及本期所用十二月稿件。不能据此排除未公开问题。
- Andrew Sutherland 的 [abc](https://math.mit.edu/~drew/abc/)、[Vojta](https://math.mit.edu/~drew/vojta/)、[Beal](https://math.mit.edu/~drew/beal/) 核验页各自报告 11、7、2 个目标。此为外部核验报告。题面里的 sorry 与被比较的解答有别。没有本地重建所有 Lean 模块，也未确认纸稿全部结论都被形式化。原问题见 [Grechuk 问题追踪页](https://jagbanwa.github.io/OpenDiophantineTracker/) 与 [作者在 MathOverflow 的说明](https://mathoverflow.net/questions/509449/is-y2zz2y-x3x23x-1-solvable-in-integers)。项目沿用 Grechuk 22 名称，追踪页按大小 H=22 和问题类型编号。
- 16 份 12 月 11/14 日完整 LaTeX 源已逐文件读取、散列并建立索引。人工研读集中在下列定理、证明接口、有关证明段和限制条件。没有逐行验证十余万行稿源。没有将全文下载等同于独立重证。

|原稿|核读的入口|本期用途|
|---|---|---|
|[Arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)|定理 1.1，234–268，秩与双误差 457 起，证书与迁移 5693、5931、6207 起|乘幂及误差结构，未把任意张量当作共享指标之积|
|[Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)|定理 A.1，386 起，分块 580 起，Hodge 线与滤过 10127、12186 起|全虚域、局部与全局泛函，未给本曲面随点变化的周期模型|
|[Simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex)|定义 1.1–2，定理 1.3，137–251，Newton cuts 1402 起|尺度一同一分布，二腿矩阵核算|
|[Absolute spectral height inequalities](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex)|定理 2.1，663–858，定理 3.3，1580 起，算术射流 6780 起|稳定旗、同轨增益、实核，指定单频带被初等吸收|
|[The abc conjecture](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026/build/main.tex)|A–D，124–272；9.1，3497 起|增长估计，动标记 B 提供 XI.3 高次部分的另一途径|
|[Vojta and strong Bombieri–Lang](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)|A，253–287；推论 1.1，308–354；B、C，372–460|只假设固定簇、有理点的 VQ；一般型假设在原面不成立|
|[Beal](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex)|1.1–3，115–156、245–250，7.3，3014 起|混合项与平方不满足纯高次幂条件|
|[Erdős–Mollin–Walsh](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex)|1.1–2，233–279；3.5，1396 起；6.6，3704 起；15.3–4，12976 起|不能从一个乘积分解制造三项强数等差列|

**证据分层。** A 为经典高度、Siegel、解消、Riemann–Roch、曲线及除子基础；B 为表中的新稿声明；C 为 MIT 报告通过的具体形式目标；D 为本地手证、反审和有限检验；E 为未给有效实现的外部数学接口与尚未封闭的猜测。论文 A、B 等定理号与此证据分层无关。尤其不能从 Beal 的形式化反推绝对谱高度主定理。
