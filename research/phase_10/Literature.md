# 公开资料与使用边界

检索截点为上海时间 2026 年 12 月 14 日。按方程、Grechuk、三次曲面、因子分配、三次根的分布及平方值交叉核查。两篇直接来源仍将本题列为公开问题。本轮没有找到解决本方程的可核验公开证明。检索有覆盖边界，不能由此断言不存在未收录的新作。

## 原题与相近结果

- [Grechuk，A systematic approach to Diophantine equations，v12 式 (5)](https://arxiv.org/html/2404.08518v12) 明确写出本式及有限或无限的问题。[同作者的三次方程新文，第 8 节末尾](https://arxiv.org/html/2612.06358v1#S8) 在 Exercise 8.8 之后讨论 Problem 1.3，列出 $P=x^3-2,x^3-x-1$ 两个情形。习题 8.8 本身是另两条方程。公开猜测偏向无穷，没有计入证明。
- [Iyer，Cubic polynomials and sums of two squares，v3，Lemma 1.6](https://arxiv.org/html/2510.25492v3) 的奇偶条件允许 $x^3-2$，可得到表示成两平方和的底数下界。这里要求的是同一对因子之和为平方。配方是 $(2z+y^2)^2-y^4=4(2-x^3)$。[Grechuk–Agbanwa 的二元二次型论文](https://arxiv.org/abs/2607.06627) 也没有免去第二个变量必须是平方的要求。见助理勘误〔原档〕。
- [Irving，The largest prime factor of X³+2，Acta Arith. 171 (2015)，67–80](https://www.impan.pl/shop/en/publication/transaction/download/product/91014#page=5) 第 2 节的引理 2.3、其前的两条理想范数区间及其后的 $W$ 上界是本轮直接用于正向估计的输入。取 $x=-n$ 正好得到该文的范数。我们只借用筛和下界与重数界，不需要最大素因子改进的具体常数。更一般的 [Ermoshin 首一三次多项式预印本](https://arxiv.org/abs/2602.03642) 的摘要所述大素数下界单独不能替代这里的双侧区间。

## 分布与计数

- [Kowalski–Soundararajan 的 CRT 集分布](https://people.math.ethz.ch/~kowalski/crt-sets.pdf) 提供频率拆分思想。X.1 需要根数加权、逐模区间误差以及共同的逆乘扭转，正文自行证明所用版本。[Pollack，Theorem A 转述 Shiu](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1) 控制粗糙部分在单位剩余类上的总权。X.1 列出模数范围及统一乘法函数假设。
- [二阶导数的 van der Corput 估计](https://spectrum.library.concordia.ca/id/eprint/978881/4/ChicheLapierre_MSc_F2014.pdf#page=36) 与 Erdős–Turán 不等式控制 X.15 的实短区间。X.17 的核直接由几何级数展开，未要求相位随机。
- [Chan–Koymans，定理 1.1](https://arxiv.org/pdf/2505.00611#page=1) 给二次域三扭指数 $0.3194$。[Beukers–Schlickewei 单位方程界的定理陈述](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-diophantineCh4.pdf#page=1) 只依赖乘法群的秩。X.7、X.19 使用两者。换回 $1/3+\epsilon$ 的类群指数会放宽 X.7 的幂，X.19 的可和性仍成立。

## 高度与条件输入

- [Ably–Gaudron，定理 1.1 式 (6)](https://www.numdam.org/item/10.1016/j.crma.2003.09.018.pdf#page=3) 沿用 VIII.3 的固定 CM 曲线和有界域次论证，X.9 取次数上界 24。[Bérczes 等，命题 4.3](https://arxiv.org/pdf/2310.09704#page=19) 取四次幂和三次无重根多项式，X.16 明示常数。
- [Goel 的 Hexagon 稿件，推论 5.5](https://hexagonmath.org/pdf/2612.01636v1#page=20) 带有有效截断 Vojta 前提。编号与 [arXiv 上的同号文章](https://arxiv.org/abs/2612.01636) 属于不同平台。X.5 单独列出所需假设 H 及更强的 H6，未依赖这些新手稿的无条件正确性。
- 核查了 [OpenAI 预印本目录](https://github.com/openai/math/tree/main/preprints)、Sutherland 的 [Vojta 检验](https://math.mit.edu/~drew/vojta/) 和 [abc 检验](https://math.mit.edu/~drew/abc/)。内核重放、题面对应、文章数学内容及其对本曲面的适用性须分别审查。本项目没有独立核准这些新主张，未把它们升级为无条件输入。详见助理的当日记录〔原档〕，以后应重新查核实时页面。
