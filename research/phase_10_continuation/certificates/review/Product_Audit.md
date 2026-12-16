# R8｜X.13 乘积高度条件推论审查

**在假设 V 下，X.13 成立。** 已直接核对 2026-12-11 版手稿 Theorem A 的入口、公开 Lean 检查的范围及昨日 X.2、X.5 的接口。乘积点的模型和最小定义域均可明确给出。低比值计数无条件，次数上限 5 是这套估计达到线性总上界的适用范围。外部定理的证明未在本轮独立审查，X.13 保留条件性状态。核查对象为本轮 Product_Height.md 第 3–50 行。

## 1. V 与外部声明匹配

- **直接原文。** 固定提交 0a7d702ba75d 的 2026-12-11 稿件 §1.1 在光滑、proper、整的数域簇上，要求约化几何正规交叉边界 $D$ 与大线丛 $A$。给定计数模型、$r\ge1$ 和有理 $\epsilon>0$，Theorem A 声称存在固定真闭集 $Z\supseteq D$ 及常数，对最小定义域 $F=K(P)$ 满足 $[F:K]\le r$ 的 $Z$ 外点给 $h_{K_X+D}\le d(F)+N^{(1)}+\epsilon h_A+C$。同一节明确，即使同时接触多个边界分量，每个保留的有限位也只计一次。$d(F)=\log|\Delta_F|/[F:\mathbb Q]$，系数为 1。该节另给任意通常 Weil 高度、以 $O(1)$ 吸收高度选择的版本。本应用只需这些存在性，不依赖有效性、强 Bombieri–Lang 或另一篇有关最小模型整点的手稿。 [12 月 11 日原稿 TeX，§1.1](https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)
- **几何。** $E:w^2=t^3+1$ 的非零不变微分使 $K_E$ 平凡，外积使 $K_{E^m}$ 平凡。$D=\sum_i\mathrm{pr}_i^*[O]$ 的相交处由不同因子的局部参数定义，所以是约化简单正规交叉除子。线丛为各 $\mathcal O_E(O)$ 的外张量积，因各因子次数为 1 而 ample。直接对照形式 Big 时，$n\ge1$ 有 $h^0(E,\mathcal O(nO))=n$，故 $h^0(X,\mathcal O(nD))=n^m$，符合其截面增长定义。取 $K=\mathbb Q,r=6,A=\mathcal O_X(D),\epsilon=1/2$，移项便是 (9)。
- **模型和计数。** 取标准射影三次曲线 $\mathscr E/\mathbb Z[1/6]$，其判别式为 $-432$。乘积 $\mathscr E^m$ 是 proper，泛纤维为 $E^m$。各坐标原点的闭包是对应的相对截面拉回，平坦且泛纤维稠密，所以 $D$ 的闭包是这些相对除子的并。2、3 与无穷位按原稿约定排除。一次接触针对乘积点落入此并集，计数遍历素理想，不遍历分量。换固定模型只引入有限坏位的有界差，本应用的模型及其排除位不随 $c$ 变化。
- **高度。** $t^3:E\to\mathbb P^1$ 的极点除子为 $6O$。$\tfrac16\sum_i h([1:t(P_i)^3])$ 是 $\mathcal O_X(D)$ 的 Weil 高度，可在 $O$ 按 $\infty$ 延拓。为匹配形式高度，考虑全整数射影模型 $Y^2Z=X^3+Z^3$。$O$ 附近令 $x'=X/Y,z'=Z/Y$，有 $z'(1-z'^2)=x'^3$，故 $t^3=(1-z'^2)^3/x'^6$，在此图用倒数延拓，且 $x'$ 切出原点截面。截面之外 $Z\ne0$。因此拉回 $\mathcal O(1)$ 为 $\mathcal O(6O)$。各因子的标准射影赋范外积在 $\mathcal O(D)$ 上取六次方根，有限处由整模型给格，无穷处用连续范数，给所需 Weil 高度。这是数学接口说明，本轮未在 Lean 中构造这些输入。
- **最小域与承载域。** Theorem A 和 pinned FieldOfDefinition 都用最小域。给定最小域 $F\subseteq L$，同一 proper 模型的接触在每个 $\mathfrak p\mid\mathfrak q$ 保持，且由剩余域扩张反映。折算到分母 $[L:\mathbb Q]$，底层一次接触的权重是 $\sum_{\mathfrak p\mid\mathfrak q}e_{\mathfrak p/\mathfrak q}\log N\mathfrak p$，在 $L$ 上是 $\sum_{\mathfrak p\mid\mathfrak q}\log N\mathfrak p$。其差由相对不同指数至少为 $e_{\mathfrak p/\mathfrak q}-1$ 补偿。因此 $d+N^{(1)}$ 在扩到承载域时不减，单独的 $N^{(1)}$ 未必不减。原稿 §1.2 已就三标记直线写出同一局部计算。故 V 用任意承载域的措辞可由最小域版本推出。本应用的高比值点还可直接证明 $F=L$。 [固定版 Lean 的定义与声明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean#L1235-L1433)
- **公开检查。** MIT 页面核查的是提交 0a7d702ba75d 的 challenge 与 solution，构建版本 Lean 4.34.1、Mathlib d13f23b7。TruncatedVojta 的八项通过包含定理陈述比较和若干内核检查。Lean 4.36.0 的 lake comparator 仍报告辅助类型类证明常量不一致。检查者说明差异在辅助证明项，并把 challenge 是否准确表述论文留在检查范围之外。公开检查的通过项与本轮接口核对均未独立核准整篇外部证明。所查版本与公开检查页未见另列数学勘误稿。 [Sutherland 的独立检查状态](https://math.mit.edu/~drew/vojta/)

## 2. 高比值乘积与共同域（第 26–36 行）

令 $s\in\mathbb Z,\ |s|\le B,\ c=f(s)\ne0$。选 $\lambda^6=c$ 及 $L=\mathbb Q(\lambda)$，$[L:\mathbb Q]\le6$。变换 $(T,W)\mapsto(t,w)=(T/\lambda^2,W/\lambda^3)$ 单射入 $E(L)$。高比值点有 $\alpha=t^3=T^3/c,\ h(\alpha)>\delta\log B>0$。若 $T=0$ 或 $W=0$，则 $\alpha=0,-1$，不可能高比值。因 $t/w=(T/W)\lambda$，任一高比值点的坐标能恢复 $\lambda$，故任何高比值元组的最小定义域恰为 $L$，包括重复选点。

对每个不除 $6c$ 的有限处，$\lambda^6=c$ 为单位，故 $\lambda,t,w$ 分别为单位、整元、整元。仿射坐标的约化避开各坐标的 $O$。对基素数 $p\mid c$，
$$
 \frac{1}{[L:\mathbb Q]}\sum_{\mathfrak p\mid p} \log N\mathfrak p
 =\frac{\sum_{\mathfrak p\mid p}f_\mathfrak p}{[L:\mathbb Q]}\log p\le\log p .
$$
因此乘积的归一化计数至多 $\log\operatorname{rad}|c|\le\log|c|$。没有 $m$ 的重数因子。

$X^6-c$ 的判别式绝对值 $6^6|c|^5$。$\lambda$ 的最小多项式是首一整系数因子，其判别式乘另一因子判别式和平方结果式给上述判别式。整元生成序的判别式再含域判别式作因子。故 $\log|\Delta_L|\le5\log|c|+O(1)$。若 $L=\mathbb Q$，判别式项为零。否则分母至少 2。于是右端至多 $\tfrac72\log|c|+O(1)\le\tfrac{35}{2}\log B+O_f(1)$。左端对全体高比值元组大于 $\frac{m\delta}{12}\log B=\frac{625}{24}\log B$，严格余量为 $\frac{205}{24}\log B$。所以大 $B$ 统一使 $S^m\subseteq Z$，其中 $S$ 为该纤维的高比值点集。未归一化的 $30\log B$ 不足以完成此比较。

$U=E\setminus O$ 仿射，$Z\cap U^m\subsetneq U^m$，故有非零正则函数 $G$ 在其上消失。固定其他坐标后，非零一元限制的极点只在 $O$，其阶数由任一多项式代表的坐标权 $2,3$ 给出统一上界 $M$。若 $\#S>M$，取 $M+1$ 个不同点，固定其余坐标在该集合后放开第一坐标，零点数迫使一元限制为零。逐一放开每个坐标得 $G=0$ 于 $U^m$，矛盾。由此每纤维高比值数至多为固定 $M$。$Z,M$ 和大 $B$ 阈值在给定 V、$f$ 后固定。有限初段涉及的非零 $c$ 由固定光滑 Mordell 曲线的 Siegel 有限性吸收。

## 3. 低比值、次数界与旧输入（第 38–48 行）

- $T=0$ 或 $W=0$ 每个 $s$ 只有有界个点。对其余 $\alpha$，写成既约 $p/q,\ q>0$。高度 $\le\delta\log B$ 使 $|p|,q\le B^\delta$，故有 $O(B^{2\delta})$ 个比值。固定 $\alpha$ 后 $T^3/c$ 和 $W^2/c=\alpha+1$ 都固定，所以任意两组的 $c/c_0$ 同时为有理立方和有理平方，必为正的有理六次方。逐素数取指数模六，给同一带符号的无六次方因子代表 $c_*$，所有 $c=c_*j^6$ 且 $j\ge1$ 为整数。故至多 $O_f(B^{d/6})$ 个 $c$，一个 $c$ 至多 $d$ 个 $s$，每个 $c,\alpha$ 至多两组 $T,W$。
- 低比值总数为 $O_f(B^{d/6+1/8})$。$d=4,5,6$ 时指数分别为 $19/24,23/24,9/8$。当前阈值下 5 是仍给 $O_f(B)$ 的最大整数次数。把 $\delta$ 改成任意更小但固定的正数也无法用同一个粗计数得到一般六次的线性界。这是方法的适用边界。$f$ 的重根不影响证明。把高低两类和特殊坐标相加即得 (10)。
- 12 月 14 日版 X.2 在固定 $0\le\theta<\lambda_0=(3-\sqrt3)/6$ 下计全部 $|x|\le N,\ \min(|u|,|v|)\le N(\log N)^\theta$ 的整点，含两符号与零平方，给 $N(\log N)^{-(\lambda_0-\theta)/3+\epsilon}$。取固定 $\theta=2\lambda_0/5$ 在范围内。余下由 $|uv|\le N^3+2$ 得 $|y|\ll N(\log N)^{-\theta/2}$。固定 $s=y$ 的单射 $T=-4x,\ W=4(2z+y^2)$ 正对应昨日 X.5 的仿射整点求和 $H(B)$。取 $f(s)=16(s^4+8)$ 后由 (10) 给 $H(B)=O(B)$，有限初段可吸收。两个节省指数都是 $\lambda_0/5=(3-\sqrt3)/30$。
- $A(N)$ 是整点总数，$M(N)$ 是有解横坐标数。若引用 IX.5，则以固定 $q>1$ 的 Hölder 给
  $$
    \sum_{|x|\le N}R(x)^k
    \le M(N)^{1-1/q}\left(\sum_{|x|\le N}R(x)^{kq}\right)^{1/q}.
  $$
  对给定固定实 $k\ge1$ 和 $\epsilon>0$ 取 $q$ 充分大且固定，并在点数界中先用较小误差指数，即可吸收任意小的指数损失。V 的条件保留，得到全体整点的稀疏上界，未判定总点数有限还是无限。

小范围精确检验从 $|T|,|W|\le50$ 取 $c=W^2-T^3\ne0$，验证了 4,845 个非特殊比值类的同一带符号六次幂剩余代表和每个 $c$ 至多两个点，其中 143 类出现多个不同 $c$。
