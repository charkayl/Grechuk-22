# 独立审查与证据边界

两名 Luna Low 分别承担计算与检索、整理。本次没有对任何新定理做 Lean 形式化。下表“通过”指同一项目中不同代理对数学论证的审查，不能代替发表、外部同行评审或内核验证。

|项目|审稿原件|检查内容|
|---|---|---|
|VIII.1、3、24、25|[初审](certificates/review/Initial_Audit.md)|二进形式群、删掉的两个点、固定复乘模型及反例。|
|VIII.2–5|[计数](certificates/review/Count_Audit.md)|单位方程恢复参数、域次数、根重数、大小倍数分离。|
|VIII.6–8|[二倍](certificates/review/Y_Double_Audit.md)|矩形引理、奇偶性、四档计数。尤其 $rt\mid3x$ 只作必要条件。|
|VIII.26|[输入横坐标](certificates/review/X_Box_Audit.md)|输入端分母式、$8/11$ 截断及有序点对。|
|VIII.9–12|[有理前驱](certificates/review/Terminal_Audit.md)|3 处不能用好约化，联合模 8、9 后两类成立。立方单位方程、二倍三变量非平方和最后一步逻辑均通过。|
|VIII.13–14|[截面](certificates/review/Conic_Audit.md)|首一性、特征多项式、两端异号及 Vieta 商。|
|VIII.15–18|[根盘](certificates/review/Disks_Audit.md)|复跑 v2 并核对完全相同的 32 项。复核首次半径、椭圆映射分歧和双根提升。|
|VIII.19–21|[奇倍与单极点](certificates/review/Single_Audit.md)|核对奇倍整除和根基幂界，独立复跑 2,599,051 项。|
|VIII.22|[原始点](certificates/review/Primitive_Audit.md)|复核高度误差、非扭性、穷尽上限及两个具体点。|

VIII.23 是直接求差和配方，VIII.27 的一般停止算法由主代理在上述审查后提炼。它们未另交 Sol 作完整独立审计。程序的两个核心负例已有独立高度证明，另有扭点正例和重跑。没有使用样本为一般点的终止性作证明。

## 更正与适用范围

* 初次平方类论证在 3 处存在缺口，已用独立的模 9 计算修复。最终 $e=1,-2$ 只在指定 $z,z'$ 二倍且输出整时成立。
* 早期主表误合并二次常数项。计算代理的另一种标准化暴露了问题。修复后 [v2](certificates/lead/conic13_v2.py) 与 Numba〔原档〕 在全部候选上经同一规范逐项一致。计算代理的早期数组长度和候选统计问题也已修复。未使用未订正表。
* 早期符号笔记称 25 个系数槽位独立。精确复算表明其中 8 项恒零。VIII.18 的证明用商模型，完全不以槽位数为依据。
* 历史 VII.9 没有被本轮反例推翻。引用历史结果时保持其计算辅助或理论审查层级，没有重新审计全部旧消元。
