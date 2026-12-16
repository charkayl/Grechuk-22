# OpenAI/math 十二月稿本、形式化范围与 Grechuk 22 的适用条件

核对日为 2026-12-16，依据 [公开树 d8a83e95f2784780115951f4e26343f0de305676](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676)。以下 L 指该版本原文件的行号。本文核对陈述、依赖及应用步骤，不声称独立重建全部论文证明或本地复跑 Lean。外部结果用于推导时保留准确前提。

## 一　发行及勘误记录

- 本地 Git 非浅历史与远程 `refs/heads/main` 在检查时同为上述提交。[history.md L5–41](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md#L5-L41) 将 12 月 11 日署期的 382、383 等稿列在 12 月 12 日发布中，对应 [PR 8](https://github.com/openai/math/pull/8)，提交 `2c4c41b`，合并 `0a7d702`，美国西岸时间 12 月 12 日 09:28。385 的四篇稿署期 12 月 14 日，对应 [PR 9](https://github.com/openai/math/pull/9)，提交 `b114a05`，合并 `d8a83e9`，西岸时间 12 月 14 日 23:46，即北京时间 15 日 15:46。12 月 4 日的 381 涉及四维拓扑。
- `git log --name-status -- 'preprints/*December-1*/build/main.tex'` 显示所查稿源各有一次新增，第二次合并未修订 12 月 11 日的稿源。本次未见这批目标稿件被撤回的版本记录。[10 月 7 日的三篇撤稿](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md#L112-L122) 关乎阿贝尔八维簇和 K3，不属于此批。检查时也未检索到对本批纸稿的正式同行复核结论。仓库[自述 L3–21](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md#L3-L21) 强调核验进度不同，[形式化目录 L2321–2322](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/formalization.yaml#L2321-L2322) 的审查状态仍标 `unchecked`。
- 第二次合并改动 `MinimalFourTermException.lean` 和三份 Vojta Comparator 题面中的辅助项匹配，还改了 `EffectiveZilberPink.lean`。据下列 MIT 记录，前四者 12 日有 Comparator 比较失败，15 日重跑均通过，四者的解答导出与 12 日一致。不可把这件事扩大为所有仓库源文件都没变。示例是 `lean/OAI/NumberTheory/ABC/Witt/Shape.lean` 在第二次合并新增。
- [382 范围 L14–24](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/382.md#L14-L24) 明说通用张量界、Hodge 滤过的赋值比较等不在 Comparator 题面中。[385 范围 L10–23](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md#L10-L23) 明说 Beal 的 Lean 证明与原稿不同，另三篇主结果不在该组形式化范围。不能由 Beal 导出重放成功为 EMW、谱高度或 ATG 整套论证背书。

## 二　外部核验的可复查范围

Andrew Sutherland 在 MIT 主页公布了使用 Claude Code 的检查。版本均为 `d8a83e95f278`、Lean v4.34.1、Mathlib `d13f23b7`。各组存在重叠依赖，模块数不能直接求和。

|12 月 15 日 UTC 的检查页|文件及目标数|解答依赖模块数|题面与配置散列清单|
|---|---|---:|---|
|[abc，14:23](https://math.mit.edu/~drew/abc/)|ClassicalABC 3，EffectiveABC 6，SharpHigherABC 1，MinimalFourTermException 1|1189|[8 个文件](https://math.mit.edu/~drew/abc/logs/challenge-files.sha256)|
|[Vojta，15:13](https://math.mit.edu/~drew/vojta/)|TruncatedVojta 3，EffectiveVojta 3，UnboundedVojta 1|1789|[6 个文件](https://math.mit.edu/~drew/vojta/logs/challenge-files.sha256)|
|[Beal，15:21](https://math.mit.edu/~drew/beal/)|Beal 1，FermatLastTheorem 1|925|[4 个文件](https://math.mit.edu/~drew/beal/logs/challenge-files.sha256)|

我将上述 9 份题面与 9 份 JSON 配置的原始字节同时对照 MIT 公布的 SHA-256 和固定提交的 Git blob ID，18/18 一致。逐项见 [mit_hash_check.csv](mit_hash_check.csv)。没有执行仓库脚本。散列比对只核对检查对象身份。

三页均报告沙箱构建、逐模块 leanchecker 和 lean4lean 重放及 Comparator 通过，目标仅依赖 `propext`、`Classical.choice`、`Quot.sound`。题面中的 `sorry` 为待比对位置，不能据此判断解答含占位证明。Beal 页也列出跨版本 lean4lean 无法读旧导出的检查项及首次并发检查内存耗尽，后改为串行，逐模块检查完成。ClassicalABC 和 Beal 有另一题库表述的文本比对。对复杂的 Weil 高度、截断计数及几何编码，重放可信度与定义是否准确对应传统命题仍需分别判断。

## 三　整数 abc、动除子与四项情形

### 1. 纸稿的明示结果

依据 [The abc conjecture](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L272)。

- 定理 A，L124–137。令 $T_0(v)=v,\ T_{j+1}(v)=2^{T_j(v)}$。互素正整数 $a+b=c$，$\epsilon>0$，有 $c\le\max\{T_6(10^{15}(1+\lceil1/\epsilon\rceil)),\operatorname{rad}(abc)^{1+\epsilon}\}$。正有理 $\epsilon$ 的最优乘数可计算。具体证明见 L4996 起，数值界用 Vojta 稿附录 A 定理 A.1，L7899–7906。该稿 L356–368 交代反向引用的是 abc 的独立算术引理。abc L3497–3524 的定理 9.1 明用 12 月 11 日 Adelic 稿定理 A.1 的前三项，全虚域上的公共几何张量泛函和各赋值泛函的概率分布须同时适用，不能按每一个张量随意另选。
- 定理 B，L166–210。次数 $\le d$ 的数域 $K$，无重根 $r$ 次二元齐次式 $F$，$r\ge3$，$P\in\mathbb P^1(K)$ 不在零除子，$\eta>0$，则 $(r-2-\eta)h(P)\le N_K(F,P)+C_{d,r,\eta}(1+h(F)+d_K)$，$d_K=\log|\Delta_K|/[K:\mathbb Q]$。系数与点分别局部原始化，接触素理想计一次。移动的系数高度不能随意并入常数。
- 定理 C，L212–250。光滑几何整射影曲线，嵌入次数 $N$，亏格 $g$，有限 Galois 稳定标记 $D$。左侧斜率 $(2g-2+\#D)/N-\eta$。右侧有标记截断项及 $O(1+\sum h(F_i)+\sum_{Q\in D}h(Q)+d_K)$，常数依赖 $\eta$、域次数、嵌入及方程等复杂度上界。用在变动的亏格一纤维时，去掉标记便没有正斜率。
- 定理 D，L252–272。$0<\eta<1$ 时，统计 $\log\operatorname{rad}(abc)\le(1-\eta)\log c$ 所在 $\log_2 c$ 二进区间的数目，三重指数常数可用 $10^{12}$。该计数未给出最高区间的位置。

### 2. 必须单独查 Lean 参数

[383 的索引](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/383.md#L19-L36) 连接题面。[EffectiveABC L19–31 与 L59–103](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveABC.lean#L19-L103) 实用的参数为
$$
 \eta=\delta/(1+2\delta),\quad W=2^{\lceil64000/\eta\rceil},\quad
 D=2^{W^{50}},\quad H=2^{D^3},\quad K=3^H.
$$
实数 $\delta>0$ 给出 $c\le K\operatorname{rad}(abc)^{1+\delta}$，另有 $\log c\ge H$ 时的严格对数根基界及 $c\ge K$ 时比值严格小于 $(1,1,2)$ 的结论。对正有理增量给出极值及取到极值的三元组的原始递归可计算性。不能把这个题面照抄成纸稿的六层塔公式。

[SharpHigherABC L16–63](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/SharpHigherABC.lean#L16-L63) 对 $n+1$ 项非零、和为零的坐标，要求相对坐标比域次数不超过 $b$，前 $n$ 坐标避开有理齐次超曲面。仅在 $n=2$ 强制例外多项式为 1。取两域都为 $\mathbb Q$，互素整数向量有
$$
 \log\max|a_i|\le(1+\epsilon)\log\operatorname{rad}\!\left(\prod a_i\right)+C
$$
于例外集外。一般域另有相对分歧和基域代价。这里是各坐标的整体公因数为 1，无须两两互素。

[MinimalFourTermException L292–385](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/MinimalFourTermException.lean#L292-L385) 对实数 $c>1$ 给出最小闭例外集。其曲线判据含等号，正规化亏格 $0$ 时 $m\ge c(r-2)$，亏格 $1$ 时 $m\ge cr$，其中 $m$ 为曲线次数，$r$ 为正规化上的边界点数。$c$ 有理时保证例外曲线方程与乘积可计算。该题面没有声称同时算出这个最小例外集对应的加法常数，也没有声称这些曲线在本题覆盖面上都能产生无限整点。


## 四　Vojta、Bombieri–Lang 及其边界

依据 [Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L460)。

- 定理 A，L223–296。数域 $K$ 上光滑、固有、整的 $X$，几何正规交叉约化除子 $D$，大线丛 $A$，有限排除位及指定模型。给定高度表示、次数上界 $r\ge1$ 和正有理 $\epsilon$，可算某个含 $D$ 的真闭集 $Z$ 及正整数 $C$，对 $F=K(P)$、$[F:K]\le r$、$P\notin Z$ 有
$$
 h_{K_X+D}(P)\le \frac{\log|\Delta_F|}{[F:\mathbb Q]}
   +\frac{1}{[F:\mathbb Q]}\sum_{\mathfrak p\not\mid S_0,\;\bar P\in\mathcal D}
        \log\#\kappa(\mathfrak p)+\epsilon h_A(P)+C.
$$
  交叉处仍只记一次。任意 Weil 高度和实数正容差使用 $O(1)$ 表述。正维时可以指定整数常数，代价是可调整 $Z$。L283–287 不承诺判断几何输入的有效性或搜索时间。[EffectiveVojta L959–1058](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveVojta.lean#L959-L1058) 要求合法编码，用 `Partrec` 表述部分递归函数在合格输入上的存在和正确性。猜测例外集、忽略正维例外或任意删除 $C$ 都不由此推出。
- 推论 1.1，L308–354。三标记射影线给有界次数点的有效 abc。L331–346 的分歧补偿允许换到包含最小定义域的数域。具体核对见 [recheck.md](recheck.md)。[TruncatedVojta L282–292](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/TruncatedVojta.lean#L282-L292) 直接量化定义域选取。[UnboundedVojta L263–299](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/UnboundedVojta.lean#L263-L299) 的变基域结论另有基域次数、根判别式代价及相对分歧费，不等于删去判别式。
- 定理 B、C，L372–460。射影几何整对须为对数一般型。$E(X,D)$ 含边界及相对边界非对数一般型的所有正维子簇。B 在其补集上要求 $0<c<\tau$，$\tau$ 为文中逐子簇赝有效阈值的下确界。C 断言固定有限生成扩域和相应有限生成整环上的有限性，边界非空时仅限整截面。L457–460 明说未给出计算 $E$ 或其补集整点的有效算法。

## 五　Beal、广义 Fermat 与强数

依据 [Beal’s conjecture and primes of order three](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L113-L329)。

|原文位置|前提与结果|本题限制|
|---|---|---|
|定理 1.1，L115–133，另核 [Beal 题面 L22–26](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/Beal.lean#L22-L26)|正整数底数、三个整数指数都至少 3 的 $x^i+y^j=z^k$ 有公共素因子。等指数推出 FLT，L706 起|本题含平方及非常数混合项。移项与取绝对值不会使乘积自动成为三次以上纯幂。|
|定理 1.2，L135–156，推论 7.3，L3014–3018|两两互素非零三项和为零，每项所有素因子均至少三重。$M=\max\vert T_i\vert $，$P(T)=\prod_{p\ge5,\ v_p(T)=3}p$，则 $M<2^{65}P(T_iT_j)^{37500/5027}$，也有 $M<2^{42}P(T_1T_2T_3)^{17550000/4362877}$。至少两项在 3 以外均四重时 $M<2^{57}$。推论用有限计算给出至少两项各有 $p\ge5$ 恰三重。|“所有素数阶均高”与“整体纯幂”有别。$2-x^3=z(z+y^2)$ 的常数 2 只有一重，右侧常有一重素数。|
|定理 1.3，L245–250|Eisenstein 整数环中原始三项皆四重时 $H<37.54$，$M<2^{55}$。|需给出相应代数整数及理想分解，不能直接移用到任意扩域。|
|§1 广义 Fermat，L187–217|固定双曲签名的本原解有限性引用 Darmon–Granville。跨签名对正整纯幂值用 abc A 取 $\epsilon=1/42$，倒数和至多 $41/42$，得 $M\le T_6(43\cdot10^{15})$。这是幂值三元组的界，且非 Beal 证明所需。|本题的 $1/2+1/3+1/4=13/12$，还多常数项和系数。双曲签名条件均不成立。|
|定理 8.1、推论 8.2，L3178–3181、3424–3438|$x\ge2,n\ge12$ 的等比和 $(x^n-1)/(x-1)$ 含阶一或二的素数。正 Nagell–Ljunggren 的 $x,y>1,\ n>2,\ q\ge2$ 仅三组。|原方程未给该等比和结构。|
|定理 9.1、推论 9.4，L3462–3489、3663–3683|非零有理数的两个带号幂之和为 1，指数至少 2 且不全为 2 时仅 $9-8$，另有重复指数排除。|将本题除以某项后，系数须能吸收进对应有理幂，且仍须真正只有两个幂。|

Beal L270–310、L1246–1264、L1300–1309 使用次数 6、12 的两个覆盖及绝对谱高度定理 3.3（[L1580 起](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1580)）。非有理标记、有限位线性检验和局部损失逐项落实后，高度成本才分别是 $H/6,H/12$。这段论证及 7.3、8.1、9.1 都不能仅凭 385 的两条 Comparator 目标推定已核验。

依据 [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L231-L324)。

- 定理 1.1、1.2，L233–279。正整数含 1，强数指每个素因子阶至少 2。$n>d>0$ 且 $n-d,n,n+d$ 全强，则 $d\ge3$ 且 $d>n^{1-3/\sqrt{10}}/52$。若 $P(m)=\prod_{p\parallel m}p$，则 $P(N-1)P(N)P(N+1)>N^\chi/1173$，$P(N)P(N^2-1)>N^\chi/2345$，$\chi=5/3-\sqrt{5/2}$，$N\ge2$。此处 $P$ 与 Beal 记号意义不同。
- 定理 3.5，L1396–1410，需 L1256–1292 的算术数据，包括 $E$ 全虚且对 $\mathbb Q$ 为 Galois、$[E:F]\ge2$、积分行共轭张成二维、$\mathrm{GL}_2(\mathcal O_F)$ 标架、稳定余量 $>R/f$ 和每个嵌入的一阶提升下界。定理 6.6，L3704–3734，涉及同时实现的窗口测试、均值与受限的无穷位代价，依赖同时赋值比较定理 1.3（[L215 起](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215)）。该乘积公式又是绝对谱高度论文的输入。
- 定理 15.3，L12976–13033，对互素 $N>D>0$ 计入 $P(N),P(N^2-D^2)$ 及 $\log D$，没有把非强项免费删除。定理 15.4，L13042–13054，步长 1 和 2 给出中心加权截断。命题 16.1，L14274–14286，另靠有限枚举。本文未复跑枚举。
- $u=-z,\ v=z+y^2$ 满足 $uv=x^3-2,\ u+v=y^2$。取 $n=|x|^3,d=2$ 时只知一侧与 $|uv|$ 有关，既不保证另外一侧强，也不能从乘积分解推出强性。例 $(x,y,z)=(8,7,-15)$ 满足原方程，此时 $n=512$，而 $n-2=510=2\cdot3\cdot5\cdot17$ 与 $n+2=514=2\cdot257$ 都不强。把 $u,v$ 当作等差数列两端同样缺少正性、整中心及强性。

## 六　对原曲面的直接检验

置 $w=2z+y^2$。等价整数模型为 $w^2+4x^3=y^4+8$，反向由模 2 保证 $w\equiv y^2$。以下两条检查分别说明直接高度估计的限度。

1. 置 $M=\max(4|x|^3,w^2,y^4,8)$。四个非零坐标 $(4x^3,w^2,-y^4,-8)$ 的整体公因数至多 8，原始化后高度至少 $\log(M/8)$，根基至多 $2|xyw|\ll M^{13/12}$。在四项 abc 例外集外，得到 $|xyw|\gg M^{1/(1+\epsilon)}$。从而任意固定 $\eta>0$ 可得
$$
 |x|\gg M^{1/4-\eta},\qquad |y|\gg M^{1/6-\eta},\qquad
 |w|\gg M^{5/12-\eta}.
$$
   四项到和为零平面的射影映射在末坐标非零仿射图上是占优有限映射，逐项开根即可。故真闭例外集拉回仍真闭，零坐标可另并入。也可在 $\mathbb P^2$ 上取这四条一般位置直线，$K+D\sim H$，直接用有效 Vojta A 得某个可计算例外集和常数。指数 $13/12>1$，未产生整体高度上界。
2. 加权紧化 $X=\{w^2+4x^3=y^4+8t^{12}\}\subset\mathbb P(4,6,3,1)$，$D=(t=0)_{\rm red}$。锥去原点光滑，环境权重每三项互素，具有非平凡稳定子的两条坐标线与 $X$ 仅交于有限点。余维一上由伴随 $K_X\sim(12-4-6-3-1)D=-2D$，亦可在光滑商部分由加权留数直接计算。$D$ 为约化的充足 $\mathbb Q$-Cartier 除子。取在仿射部分同构的边界对数解消 $f:\widetilde X\to X$，全约化边界为 $\Delta$。若 $m(K_{\widetilde X}+\Delta)$ 有有效代表，则推前给 $-mD$ 的有效代表，与充足除子交数为负矛盾。故对数 Kodaira 维数为 $-\infty$，无法直接满足 B、C 的对数一般型条件。换到带边界的基底曲线与椭圆曲线乘积上另有用途，见 [recheck.md](recheck.md)。
