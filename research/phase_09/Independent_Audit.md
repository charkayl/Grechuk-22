# 独立审查与验收边界


## 逐项审查

|范围|原始报告|处理结果|
|---|---|---|
|定义、VIII.19、20、27|[首轮](certificates/review/Initial.md)|保留 $y=0$ 扭点例外。平方自由输入和平方自由目标不能互换。严格逆向减小坐标已有六扭反例。|
|IX.1–5|[一阶初审](certificates/review/Linear_Count_Audit.md)、[全矩逐行核验](certificates/review/All_Moments_Audit.md)|采用最终全矩报告。确认极不平衡盒的双线性界、短因子分组、对角筛权反演和大矩下的交叉块估计。正式证明加写了反演公式和向量计数指数。|
|IX.6、8–11|[有限素支撑](certificates/review/Odd_Audit.md)|采用四次扭曲的较强 $q\le p$；给出单位方程后的尺度恢复、负 $ab$ 及有界输入后的全部倍数判定。没有从 $M_n^4\mid A$ 直接推出有限性。|
|IX.12–14、23|[固定倍数归约](certificates/review/TwoStep_Audit.md)、[初等复算](certificates/review/Elementary_Audit.md)|第二步取二倍的论证经审查。主代理另由中间横坐标整性推广到所有偶倍。三、五倍另经 Sol 独立核算。全六个倍数由两套不同算法比对。|
|IX.15a、18–19|[分支和深度](certificates/review/New_Branching_Audit.md)|确认模扭群的公倍数论证，增长系数 $5/2$ 只用于有限深度计数。IX.15b 的同点不等式为主代理补充。|
|IX.16–17|[对称商和退化圆盘](certificates/review/Symmetry_Audit.md)|满秩计算与变号商约化已单独核查。第二个盘无整种子要求，表的筛选不依赖 $Y$ 取平方值。平面亏格推导由主代理给出。|
|IX.20–22|[周期可逆规则](certificates/review/Switch_Audit.md)|Sol 核过两侧模置换及周期态有效界。平方间距和同步乘积图是主代理补充，后者已精确重放。|
|IX.7、24|[原始性判据数据](certificates/compute/primitive/results.json)、[独立核验](certificates/lead/verify_fibers.py)|主代理推导一次赋值判据，计算代理作逐点核对。另用标准库验证因子枚举、各矩阵零度和 12 个目标的前驱边。旧程序与新核验共享 VIII.27 群律实现，未把它们称为独立群律实现。|

## 已修正的问题

1. 计算草稿曾把四次判别式次数写成 27。用 $I,J$ 的次数和首项重算为 18，整合后的脚本还逐项比对两个 SymPy 判别式。前述错误值未进入任何定理。
2. 第一个换因子实验把输出存成 $(X,t,B)$，漏掉交换。该表弃用。正式程序取 $(X,B,t)$，检查逆变换和 $(-2,1,-10)$ 用 $k=-2$ 到 $(0,-2,1)$。主代理的同步图直接从方程生成，并未读取弃表。
3. 前驱闭包改用精确分数读出所有来源，只有三个坐标分母均为一才作为整目标继续。两步除数初步工时估计曾使用不完整项数，正式按每组已证分解重建，12 组总和为 528。
4. [结果式原输出](certificates/compute/certificates/resultants.json) 中名为 bezout_identity 的字段实际上是一个非零多项式差。未用它作 Bézout 证书，也未用有理化 Gröbner 基控制整数公因子。IX.10 有独立的初等公因子证明。
5. 当前未发现前八阶段需撤回的主定理。未从头重审全部历史证书。VIII.25 局部反例保留，VIII.20 的 abc 推论继续带条件。

所有结论的适用范围以[正式登记](Proven_Lemmas.md)和对应正文为准。审稿草案的建议或设问不扩大正文。
